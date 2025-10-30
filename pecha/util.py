# -*- coding: utf-8 -*-


import re


def toUpper(string):
    """
    >>> data = ''' Sang gyè
    ...  chag dü
    ...  chö kyi'''
    >>> print(toUpper(data))
     SANG GYÈ
     CHAG DÜ
     CHÖ KYI
    """
    # Используем Unicode напрямую вместо байтов
    string = string.replace('è', 'È')
    string = string.replace('ü', 'Ü')
    string = string.replace('ö', 'Ö')
    return string.upper()


def normalizeVerseBreak(string):
    """
    >>> data = '  CHANG CHUB SEM CHOG RIN PO CHE'
    >>> normalizeVerseBreak(data)
    'CHANG CHUB SEM CHOG RIN PO CHE'
    >>> data = 'CHANG CHUB SEM CHOG RIN PO CHE /'
    >>> normalizeVerseBreak(data)
    'CHANG CHUB SEM CHOG RIN PO CHE /  '
    >>> data = 'CHANG CHUB SEM CHOG RIN PO CHE/'
    >>> normalizeVerseBreak(data)
    'CHANG CHUB SEM CHOG RIN PO CHE /  '
    >>> data = 'CHANG CHUB SEM CHOG RIN PO CHE   /   '
    >>> normalizeVerseBreak(data)
    'CHANG CHUB SEM CHOG RIN PO CHE /  '
    >>> data = 'CHANG CHUB SEM CHOG RIN PO CHE/MA KYE PA NAM KYE GUYR CHIG/'
    >>> normalizeVerseBreak(data)
    'CHANG CHUB SEM CHOG RIN PO CHE /  MA KYE PA NAM KYE GUYR CHIG /  '
    """
    string = string.strip()
    string = re.sub(r'\s+/\s?', '/', string)
    string = string.replace('/', ' /  ')
    return string


def _test():
    import doctest
    doctest.testmod()


if __name__ == '__main__':
    _test()
