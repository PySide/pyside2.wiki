#
# qmake mini-parser for config vars
#
from __future__ import print_function, unicode_literals, division, absolute_import

import sys
import os
import re
import itertools
import collections

'''
We read a file line by line and handle continuations.
'''

# this nice piece of code is from Alex Martelli 2009
# http://stackoverflow.com/a/1518097
class IteratorWithLookahead(collections.Iterator):
    def __init__(self, it):
        self.it, self.nextit = itertools.tee(iter(it))
        self._advance()
    def _advance(self):
        self.lookahead = next(self.nextit, None)
    def __next__(self):
        self._advance()
        return next(self.it)
    next = __next__ # for python 2.7

# small addition to give boolean behavior
class BoolIterator(IteratorWithLookahead):
    def __bool__(self):
        return False if self.lookahead is None else True
    __nonzero__ = __bool__              # python 2.x
    
    
class SourceFile(object):
    '''
    A source file reads all lines.

    '''
    def __init__(self, fname):
        self.filename = fname
        self.name = os.path.basename(fname)
        with open(fname) as fin:
            self.lines = fin.readlines()

    def _parsed_lines(self):
        '''
        reads all lines, concatenates continuations,
        strips and removes comments.
        '''
        line_seq = enumerate(self.lines)
        for idx, line in line_seq:
            while line.endswith('\\\n'):
                _, xline = next(line_seq)
                line = line[:-2] + xline
            line = line.rstrip()
            yield(idx, line)

    def parsed_lines(self):
        return BoolIterator(self._parsed_lines())


def parse_qmake(initial_fname):
    source_stack = list()
    def push(ob):
        source_stack.append(ob)
    def pop():
        return source_stack.pop()
    def filter_line(line):
        if '#' in line:
            line = line[:line.index('#')]
        return line.rstrip()
    def test_include(line):
        pat = r'\s*include\('
        return re.match(pat, line)
    def get_include(line):
        line = line.strip()
        pat = r'include\((.*)\)'
        found = re.match(pat, line)
        if found:
            return found.group(1)
        # XXX handle quotes

    curr_file = SourceFile(initial_fname)
    source_seq = curr_file.parsed_lines()
    push((curr_file, source_seq))
    while source_stack:
        curr_file, source_seq = pop()
        while source_seq:
            idx, line = next(source_seq)
            filtered = filter_line(line)
            if filtered:
                yield(curr_file.name, idx, filtered)
                if test_include(filtered):
                    fname = get_include(filtered)
                    if not os.path.isabs(fname):
                        folder, _ = os.path.split(curr_file.filename)
                        fname = os.path.normpath(os.path.join(folder, fname))
                    push((curr_file, source_seq))
                    curr_file = SourceFile(fname)
                    source_seq = curr_file.parsed_lines()

if __name__ == '__main__':
    startpath = '/Users/tismer/Qt5.4.2/5.4/clang_64/mkspecs/macx-clang/qmake.conf'
    seq = parse_qmake(startpath)
    for tup in seq:
        print(*tup)
