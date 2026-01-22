"""
Mots de la langue française.

Fonctions utilitaires pour lire un corpus de mots (un mot par ligne) et effectuer
des recherches ensemblistes : longueur, présence de sous-chaîne, préfixes/suffixes,
et recherche combinée.
"""

import random

FILENAME = "corpus.txt"
ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
VOYELLES = list("aeiouy")
CONSONNES = list("bcdfghjklmnpqrstvwxz")


def read_data(filename):
    """
    Lit un fichier contenant un mot par ligne et retourne la liste des mots.

    >>> mots = read_data(FILENAME)
    >>> isinstance(mots, list)
    True
    >>> len(mots)
    336531
    >>> mots[1]
    'à'
    >>> mots[328570]
    'vaincre'
    >>> mots[290761]
    'sans'
    >>> mots[233574]
    'péril'
    >>> mots[221712]
    'on'
    >>> mots[324539]
    'triomphe'
    >>> mots[290761]
    'sans'
    >>> mots[166128]
    'gloire'
    """
    with open(filename, mode="r", encoding="utf8") as file:
        return [line.strip() for line in file]


def ensemble_mots(filename):
    """Retourne l'ensemble (set) des mots contenus dans filename.

    Args:
        filename (str): nom du fichier

    Returns:
        set: ensemble des mots

    >>> mots = ensemble_mots(FILENAME)
    >>> isinstance(mots, set)
    True
    >>> len(mots)
    336531
    >>> "glomérules" in mots
    True
    >>> "glycosudrique" in mots
    False
    """
    return set(read_data(filename))


def mots_de_n_lettres(mots, n):
    """Retourne le sous-ensemble des mots de n lettres."""
    return {mot for mot in mots if len(mot) == n}


def mots_avec(mots, s):
    """Retourne le sous-ensemble des mots contenant la chaîne s."""
    return {mot for mot in mots if s in mot}


def cherche1(mots, start, stop, n):
    """Retourne les mots de longueur n commençant par start et finissant par stop.

    >>> mots = ensemble_mots(FILENAME)
    >>> m_z = cherche1(mots, 'z', 'z', 7)
    >>> isinstance(m_z, set)
    True
    >>> len(m_z)
    10
    >>> sorted(list(m_z))[4:7]
    ['zinguez', 'zippiez', 'zonerez']
    """
    return {
        mot
        for mot in mots
        if len(mot) == n and mot.startswith(start) and mot.endswith(stop)
    }


def cherche2(mots, cfg):
    """Recherche complexe dans un ensemble de mots.

    Args:
        mots (set): ensemble de mots
        cfg (tuple): (lstart, lmid, lstop, nmin, nmax)

    Returns:
        set: sous-ensemble correspondant

    >>> mots = ensemble_mots(FILENAME)
    >>> cfg = ('a', 'b', 'z', 16, 16)
    >>> mab17ez = cherche2(mots, cfg)
    >>> isinstance(mab17ez, set)
    True
    >>> len(mab17ez)
    1
    >>> mab17ez
    {'alphabétisassiez'}
    """
    lstart, lmid, lstop, nmin, nmax = cfg

    def starts_ok(word):
        return any(word.startswith(p) for p in lstart)

    def ends_ok(word):
        return any(word.endswith(s) for s in lstop)

    def mid_ok(word):
        for m in lmid:
            idx = word.find(m)
            if idx != -1 and idx != 0 and idx + len(m) != len(word):
                return True
        return False

    return {
        mot
        for mot in mots
        if nmin <= len(mot) <= nmax
        and starts_ok(mot)
        and ends_ok(mot)
        and mid_ok(mot)
    }


def main():
    """Appels de démonstration (tu peux commenter/décommenter)."""
    mots_list = read_data(FILENAME)
    ens = ensemble_mots(FILENAME)

    indices = [24499, 28281, 57305, 118091, 199316, 223435, 336455]
    print([mots_list[i] for i in indices])

    query = ["chronophage", "procrastinateur", "dangerosité", "gratifiant"]
    print([mot for mot in query if mot in ens])

    m7 = mots_de_n_lettres(ens, 7)
    print(len(m7))
    print(random.sample(list(m7), 5))

    mk = mots_avec(ens, "k")
    print(len(mk))
    print(random.sample(list(mk), 5))

    moo = mots_avec(ens, "oo")
    print(len(moo))
    print(random.sample(list(moo), 5))

    m_z = cherche1(ens, "z", "z", 7)
    print(len(m_z), sorted(list(m_z))[:10])

    cfg = ("a", "b", "z", 16, 16)
    print(cherche2(ens, cfg))


if __name__ == "__main__":
    main()
