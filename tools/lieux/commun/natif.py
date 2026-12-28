"""T717 : les boucles de pixels écrites en C (voir.c, caches.c, caches_epreuve.c), compilées à l'usage par `cc` dans un dossier temporaire : rien n'est gardé, rien ne peut être périmé.
Les mêmes flottants, dans le même ordre, que le calcul d'origine : -ffp-contract=off interdit les opérations fusionnées, que le processeur les connaisse ou non."""
import ctypes, os, subprocess, tempfile

ICI = os.path.dirname(os.path.abspath(__file__)); _lib = {}


def compiler(source, sortie, *reglages):
    """`source` (nom sans .c) → `sortie`. D'abord avec toutes les instructions du processeur, sinon sans. Lève CalledProcessError, ou OSError s'il n'y a pas de `cc`."""
    args = lambda *plus: ['cc', '-O3', '-ffp-contract=off', *plus, *reglages, '-o', sortie, os.path.join(ICI, source + '.c'), '-lm']
    if subprocess.run(args('-march=native'), stderr=subprocess.DEVNULL).returncode: subprocess.run(args(), check=True)


def bibliotheque(source):
    """La bibliothèque chargée, ou None sans compilateur (ou avec LIEUX_SANS_CC=1) : l'appelant a alors son calcul en Python, lent et identique."""
    if os.environ.get('LIEUX_SANS_CC'): return None
    if source not in _lib:
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, source + '.so')
            try: compiler(source, f, '-shared', '-fPIC'); _lib[source] = ctypes.CDLL(f)
            except (OSError, subprocess.CalledProcessError): _lib[source] = None; print('pas de compilateur C : %s calculé en Python, bien plus lentement' % source)
    return _lib[source]
