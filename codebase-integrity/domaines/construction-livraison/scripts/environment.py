"""Vérifier les destinations locales des environnements de demande."""

def inside(tree, relative):
    path = tree / relative
    if path.is_absolute() and not path.resolve().is_relative_to(tree):
        raise ValueError('Destination hors du worktree : ' + relative)
    for part in (path, *path.parents):
        if part == tree:
            break
        if part.is_symlink():
            raise ValueError('Lien symbolique dans une destination locale : ' + relative)
    return path
