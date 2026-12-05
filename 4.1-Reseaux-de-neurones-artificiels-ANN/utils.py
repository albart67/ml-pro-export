import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import numpy as np
import h5py
import matplotlib.pyplot as plt
import copy
from scipy.stats import gaussian_kde

torch.manual_seed(40)
np.random.seed(40)

_ACTIVATION_TYPES = (nn.Sigmoid, nn.Tanh, nn.ReLU, nn.LeakyReLU, nn.ELU, nn.GELU, nn.SiLU)
_BN_TYPES = (nn.BatchNorm1d, nn.BatchNorm2d, nn.BatchNorm3d)


def prepare_data(batch_size=64):
    # Charge, normalise, aplatit et encapsule les donnees dans un DataLoader
    with h5py.File('datasets/trainset.hdf5', 'r') as f:
        X_train, y_train = np.array(f['X_train'][:]), np.array(f['Y_train'][:])
    with h5py.File('datasets/testset.hdf5', 'r') as f:
        X_test, y_test = np.array(f['X_test'][:]), np.array(f['Y_test'][:])

    X_train_t = torch.FloatTensor((X_train / 255.0).reshape(len(X_train), -1))
    y_train_t = torch.FloatTensor(y_train)
    X_test_t  = torch.FloatTensor((X_test  / 255.0).reshape(len(X_test),  -1))
    y_test_t  = torch.FloatTensor(y_test)
    
    loader = DataLoader(TensorDataset(X_train_t, y_train_t),
                        batch_size=batch_size, shuffle=True)
    return X_train_t, y_train_t, X_test_t, y_test_t, loader


def train_model(model, train_loader, X_train_t, criteron=nn.BCELoss(), optimizer=optim.SGD,
                epochs=150, lr=0.01, track_activations=False, track_batchnorm=False,
                track_gradients=False, activation_epochs=None):
    """
    Entraine un modèle PyTorch

    track_activations : si True, capture et affiche la distribution des activations par couche à certaines epochs (la première et la dernière par défaut)
    activation_epochs : liste d'epochs spécifiques pour lesquelles afficher les distributions d'activations (si track_activations=True)
    track_batchnorm : si True, capture et affiche l'effet de la BatchNorm sur les distributions à certaines epochs (la première et la dernière par défaut)
    track_gradients : si True, capture et affiche la distribution des gradients dL/dW par couche linéaire à certaines epochs
                      Permet de visualiser le vanishing/exploding gradient selon l'initialisation (ex: init normale vs Glorot/He)
    """

    # Entraine le modele et retourne (train_losses, train_accs)
    if (track_activations or track_batchnorm or track_gradients) and activation_epochs is None:
        activation_epochs = sorted({1, epochs})

    # if torch.cuda.is_available():
    #     device = torch.device('cuda')
    #     print('GPU NVIDIA détecté')
    # elif torch.backends.mps.is_available():
    #     device = torch.device('mps')
    #     print('Apple Silicon (MPS) détecté')
    # else:
    #     device = torch.device 'cpu')
    #     print('Aucun GPU détecté, on utilise le CPU')

    
    device = torch.device('cpu')
  

    criterion = criteron
    optimizer = optimizer(model.parameters(), lr=lr)
    model = model.to(device)
    
    print(f'Loss: {criterion}, Optimizer: {optimizer}, Learning Rate: {lr}, Epochs: {epochs}, Batch Size: {train_loader.batch_size}')

    train_losses, train_accs = [], []

    for epoch in range(epochs):
        model.train()
        running_loss, correct = 0.0, 0

        for X_b, y_b in train_loader:
            X_b, y_b = X_b.to(device), y_b.to(device)
            out = model(X_b)
            loss = criterion(out, y_b)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            running_loss += loss.item()
            correct += ((out > 0.5).float() == y_b).sum().item()

        train_loss = running_loss / len(train_loader)
        train_acc = correct / len(X_train_t)

        train_losses.append(train_loss)
        train_accs.append(train_acc)

        if (epoch + 1) % (epochs // 10) == 0:
            print(f'epoch {epoch+1:3d}/{epochs}  |  '
                  f'Loss : {train_loss:.4f}  |  '
                  f'Acc : {train_acc:.3f}')

        if track_activations and (epoch + 1) in activation_epochs:
            _plot_activation_distributions(model, X_train_t, device, epoch=epoch + 1)
        if track_batchnorm and (epoch + 1) in activation_epochs:
            _plot_batchnorm_distributions(model, X_train_t, device, epoch=epoch + 1)
        if track_gradients and (epoch + 1) in activation_epochs:
            y_train_t = train_loader.dataset.tensors[1]
            _plot_gradient_distributions(model, X_train_t, y_train_t, criterion, device, epoch=epoch + 1)

    return train_losses, train_accs


def _plot_activation_distributions(model, X_data, device, epoch):
    """Capture et affiche la distribution des activations par couche à une epoch donnée.

    Layout :
        Ligne 1 (bleu)  - sorties des couches linéaires (pré-activation) : valeurs z = Wx + b
        Ligne 2 (rouge) - sorties des fonctions d'activation (post-activation) : valeurs σ(z), ReLU(z)…

    Axe X : valeur de l'activation (une valeur par neurone par exemple)
    Axe Y : count = nombre de valeurs tombant dans chaque bin parmi
             (nb_exemples × nb_neurones_de_la_couche) valeurs au total.
             Ex : couche de 16 neurones sur 1000 images donc 16 000 valeurs par histogramme.
             La couche de sortie (1 neurone) n'a que 1000 valeurs.
    """
    pre_acts = {}
    post_acts = {}
    hooks = []

    for name, module in model.named_modules():
        if len(list(module.children())) == 0:
            is_act = isinstance(module, _ACTIVATION_TYPES)
            def make_hook(n, act):
                def hook(_module, _input, output):
                    target = post_acts if act else pre_acts
                    target[n] = output.detach().cpu().flatten().numpy()
                return hook
            hooks.append(module.register_forward_hook(make_hook(name, is_act)))

    model.eval()
    with torch.no_grad():
        model(X_data.to(device))
    model.train()

    for h in hooks:
        h.remove()

    n_pre = len(pre_acts)
    n_post = len(post_acts)
    n_cols = max(n_pre, n_post)
    if n_cols == 0:
        return

    n_rows = 2 if n_post > 0 else 1
    _, axes = plt.subplots(n_rows, n_cols, figsize=(4 * n_cols, 4 * n_rows), squeeze=False)

    for col, (name, acts) in enumerate(pre_acts.items()):
        ax = axes[0, col]
        if acts.std() < 1e-10:
            ax.axvline(acts[0], color='steelblue', linewidth=2)
            ax.text(0.5, 0.5, f'Toutes les valeurs ≈ {acts[0]:.4f}\n(neurones morts)',
                    transform=ax.transAxes, ha='center', va='center', fontsize=9)
        else:
            ax.hist(acts, bins=60, color='steelblue', edgecolor='none', alpha=0.85)
        ax.set_title(name, fontsize=10, fontweight='bold')
        ax.set_xlabel('Valeur (pré-activation)')
        ax.set_ylabel('Count')
        ax.grid(True, alpha=0.3)

    if n_post > 0:
        for col, (name, acts) in enumerate(post_acts.items()):
            ax = axes[1, col]
            if acts.std() < 1e-10:
                ax.axvline(acts[0], color='tomato', linewidth=2)
                ax.text(0.5, 0.5, f'Toutes les valeurs ≈ {acts[0]:.4f}\n(neurones morts)',
                        transform=ax.transAxes, ha='center', va='center', fontsize=9)
            else:
                ax.hist(acts, bins=60, color='tomato', edgecolor='none', alpha=0.85)
            ax.set_title(name, fontsize=10, fontweight='bold')
            ax.set_xlabel('Valeur (post-activation)')
            ax.set_ylabel('Count')
            ax.grid(True, alpha=0.3)
        for col in range(n_post, n_cols):
            axes[1, col].set_visible(False)

    plt.suptitle(f'Distribution des activations par couche - epoch {epoch}',
                 fontsize=13, fontweight='bold')
    plt.tight_layout()
    plt.show()


def _plot_batchnorm_distributions(model, X_data, device, epoch):
    """Capture et affiche l'effet de la BatchNorm sur les distributions à une epoch donnée.

    Layout (3 lignes quand BN présente, 2 sinon) :
        Ligne 1 (bleu)   - avant BN  : sortie Linear z = Wx + b
                           La BN va normaliser cette distribution  moyenne 0, std 1 par batch
        Ligne 2 (vert)   - après BN  : sortie de BatchNorm, avant activation
                           Doit être une gaussienne centrée en 0 et d'écart-type ≈ 1
                           Preuve que la BN a bien "réinitialisé" la distribution à chaque couche
        Ligne 3 (rouge)  - après activation : sortie de ReLU/Sigmoid
                           Avec ReLU : moitié à 0 (valeurs négatives tuées), moitié positive
                           Avec BN : la moitié tuée est stable epoch après epoch (pas de dying ReLU)
    """
    linear_acts = {}
    bn_acts     = {}
    post_acts   = {}
    hooks       = []

    for name, module in model.named_modules():
        if len(list(module.children())) == 0:
            if isinstance(module, _BN_TYPES):
                target_dict = bn_acts
            elif isinstance(module, _ACTIVATION_TYPES):
                target_dict = post_acts
            else:
                target_dict = linear_acts
            def make_hook(n, d):
                def hook(_module, _input, output):
                    d[n] = output.detach().cpu().flatten().numpy()
                return hook
            hooks.append(module.register_forward_hook(make_hook(name, target_dict)))

    model.eval()
    with torch.no_grad():
        model(X_data.to(device))
    model.train()

    for h in hooks:
        h.remove()

    has_bn  = len(bn_acts) > 0
    rows_data = [
        (linear_acts, 'steelblue',     'avant BN  (z = Wx+b)'),
        (bn_acts,     'mediumseagreen','après BN'),
        (post_acts,   'tomato',        'après activation'),
    ]
    if not has_bn:
        rows_data = [rows_data[0], rows_data[2]]

    n_cols = max(len(d) for d, _, _ in rows_data)
    n_rows = len(rows_data)
    if n_cols == 0:
        return

    _, axes = plt.subplots(n_rows, n_cols, figsize=(4 * n_cols, 4 * n_rows), squeeze=False)

    for row, (acts_dict, color, xlabel) in enumerate(rows_data):
        for col, (name, acts) in enumerate(acts_dict.items()):
            ax = axes[row, col]
            ax.hist(acts, bins=60, color=color, edgecolor='none', alpha=0.85)
            ax.set_title(name, fontsize=10, fontweight='bold')
            ax.set_xlabel(xlabel)
            ax.set_ylabel('Count')
            ax.grid(True, alpha=0.3)
        for col in range(len(acts_dict), n_cols):
            axes[row, col].set_visible(False)

    title = 'Distributions avant/après BatchNorm' if has_bn else 'Distribution des activations'
    plt.suptitle(f'{title} à l\'epoch {epoch}', fontsize=13, fontweight='bold')
    plt.tight_layout()
    plt.show()


def _plot_gradient_distributions(model, X_data, y_data, criterion, device, epoch):
    """Capture et affiche la distribution des gradients dL/dW par couche linéaire à une epoch donnée.

    Effectue un forward+backward sur tout X_data pour calculer les gradients des poids.
    Le KDE normalise par densité (aire = 1) pour chaque couche, ce qui élimine le biais lié
    aux tailles de couches différentes (ex: fc1 a 65 536 poids, fc3 en a 16).

    Deux vues côte à côte :
        Gauche: axe X partagé  : compare les amplitudes réelles entre couches.
                                   Une spike étroite près de 0 = vanishing gradient.
        Droite: axes individuels : chaque couche a son propre axe pour voir la forme
                                    de sa distribution, indépendamment de l'amplitude.
    """
    model.zero_grad()

    out = model(X_data.to(device))
    loss = criterion(out, y_data.to(device))
    loss.backward()

    grad_dict = {}
    for name, module in model.named_modules():
        if isinstance(module, nn.Linear) and module.weight.grad is not None:
            grad_dict[name] = module.weight.grad.detach().cpu().flatten().numpy()

    model.zero_grad()

    if not grad_dict:
        return

    n_layers = len(grad_dict)
    colors = plt.cm.tab10.colors
    stds = {name: grads.std() for name, grads in grad_dict.items()}
    x_limit = 3 * max(stds.values())

    fig, axes = plt.subplots(1, 1 + n_layers,
                             figsize=(6 + 3.5 * n_layers, 4),
                             gridspec_kw={'width_ratios': [2] + [1] * n_layers})

    # ── Gauche : axe X partagé (amplitudes réelles) ──────────────────────────
    ax_shared = axes[0]
    for i, (name, grads) in enumerate(grad_dict.items()):
        kde = gaussian_kde(grads, bw_method='silverman')
        xs = np.linspace(-x_limit, x_limit, 1000)
        ys = kde(xs)
        color = colors[i % len(colors)]
        ax_shared.plot(xs, ys, color=color, linewidth=2,
                       label=f'{name}  std={stds[name]:.2e}')
        ax_shared.fill_between(xs, ys, alpha=0.12, color=color)
    ax_shared.set_xlabel('dL/dW', fontsize=10)
    ax_shared.set_ylabel('Densité', fontsize=10)
    ax_shared.set_xlim(-x_limit, x_limit)
    ax_shared.set_ylim(bottom=0)
    ax_shared.xaxis.set_major_locator(plt.MaxNLocator(nbins=5))
    ax_shared.tick_params(axis='x', labelsize=8)
    ax_shared.legend(fontsize=8, framealpha=0.8)
    ax_shared.grid(True, alpha=0.3)
    ax_shared.set_title('Axe partagé\n(amplitudes réelles)', fontsize=9, fontweight='bold')

    # ── Droite : un subplot par couche (axe propre) ───────────────────────────
    for i, (name, grads) in enumerate(grad_dict.items()):
        ax = axes[1 + i]
        color = colors[i % len(colors)]
        std = stds[name]
        xlim_local = 3 * std
        kde = gaussian_kde(grads, bw_method='silverman')
        xs = np.linspace(-xlim_local, xlim_local, 500)
        ys = kde(xs)
        ax.plot(xs, ys, color=color, linewidth=2)
        ax.fill_between(xs, ys, alpha=0.18, color=color)
        ax.set_xlabel('dL/dW', fontsize=9)
        ax.set_ylabel('Densité', fontsize=9)
        ax.set_xlim(-xlim_local, xlim_local)
        ax.set_ylim(bottom=0)
        ax.xaxis.set_major_locator(plt.MaxNLocator(nbins=4))
        ax.tick_params(axis='x', labelsize=7)
        ax.grid(True, alpha=0.3)
        ax.set_title(f'{name}\nstd={std:.2e}', fontsize=9, fontweight='bold')

    fig.suptitle(f"Distribution des gradients par couche à l'epoch {epoch}",
                 fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.show()


def train_with_val(model, train_loader, X_val, y_val, epochs=300, lr=0.001,
                   weight_decay=0.0, l1_lambda=0.0, early_stopping_patience=None):
    """
    Entraine un modele et suit la val_loss a chaque epoch.

    weight_decay             : regularisation L2 via Adam
    l1_lambda                : regularisation L1 ajoutee manuellement a la loss
    early_stopping_patience  : arrete si val_loss ne diminue pas pendant N epochs
                               et restaure les meilleurs poids automatiquement

    Retourne : (train_losses, val_losses, stopped_epoch)
    """
    # if torch.cuda.is_available():
    #     device = torch.device('cuda')
    # elif torch.backends.mps.is_available():
    #     device = torch.device('mps')
    # else:
    
    device = torch.device('cpu')

    criterion = nn.BCELoss()
    optimizer = optim.Adam(model.parameters(), lr=lr, weight_decay=weight_decay)
    model = model.to(device)
    X_val, y_val = X_val.to(device), y_val.to(device)

    train_losses, val_losses = [], []
    best_val_loss = float('inf')
    best_weights = copy.deepcopy(model.state_dict())
    patience_counter = 0
    stopped_epoch = None

    for epoch in range(epochs):
        model.train()
        running_bce = 0.0
        for X_b, y_b in train_loader:
            X_b, y_b = X_b.to(device), y_b.to(device)
            out = model(X_b)
            bce = criterion(out, y_b)
            if l1_lambda > 0:
                l1   = sum(p.abs().sum() for p in model.parameters())
                loss = bce + l1_lambda * l1
            else:
                loss = bce
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            running_bce += bce.item()

        model.eval()
        with torch.no_grad():
            val_loss = criterion(model(X_val), y_val).item()

        train_losses.append(running_bce / len(train_loader))
        val_losses.append(val_loss)

        if val_loss < best_val_loss:
            best_val_loss = val_loss
            best_weights = copy.deepcopy(model.state_dict())
            patience_counter = 0
        elif early_stopping_patience is not None:
            patience_counter += 1
            if patience_counter >= early_stopping_patience:
                stopped_epoch = epoch + 1
                break

    if early_stopping_patience is not None:
        model.load_state_dict(best_weights)

    return train_losses, val_losses, stopped_epoch



def plot_frontiere_decision(model, X_train, y_train):
    """
    Fonction pour tracer la frontière de décision d'un modèle pytorch sur un jeu de données 2D
    Args:
        model : modèle pytorch entrainé
        X_train : données d'entrainement (numpy array)
        y_train : labels d'entrainement (numpy array)
    """
    
    assert isinstance(X_train, np.ndarray) and isinstance(y_train, np.ndarray), "X_train et y_train doivent être des numpy arrays"
    
    device = next(model.parameters()).device

    xx, yy = np.meshgrid(
        np.linspace(X_train[:, 0].min() - 0.5, X_train[:, 0].max() + 0.5, 300),
        np.linspace(X_train[:, 1].min() - 0.5, X_train[:, 1].max() + 0.5, 300)
    )
    grid = torch.tensor(np.c_[xx.ravel(), yy.ravel()], dtype=torch.float32).to(device)

    model.eval()
    with torch.no_grad():
        Z = model(grid).cpu().numpy().reshape(xx.shape)

    plt.figure(figsize=(7, 5))
    plt.contourf(xx, yy, Z, levels=50, cmap='coolwarm', alpha=0.6)
    plt.scatter(X_train[:, 0], X_train[:, 1], c=y_train, cmap='coolwarm', edgecolors='k', linewidths=0.5)
    plt.title('Frontière de décision', fontsize=13, fontweight='bold')
    plt.xlabel('Feature 1')
    plt.ylabel('Feature 2')
    plt.colorbar(label='P(classe 1)')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
