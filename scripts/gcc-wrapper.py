#! /usr/bin/env python3
# -*- coding: utf-8 -*-

import errno
import re
import os
import sys
import subprocess

allowed_warnings = set([
    "fdt.c:932",
    "hid-magicmouse.c:579",
    "sysrq.c:956",
    "hci_sock.c:980",
    "pppopns.c:296",
    "pppopns.c:305",
    "pppopns.c:336",
])

ofile = None

warning_re = re.compile(r'''(.*/|)([^/]+\.[a-z]+:\d+):(\d+:)? warning:''')
def interpret_warning(line):
    line = line.rstrip('\n')
    if 'drivers/kernelsu/' in line or 'KernelSU/' in line:
        return
    m = warning_re.match(line)
    if m and m.group(2) not in allowed_warnings:
        print("error, forbidden warning:", m.group(2))
        if ofile:
            try:
                os.remove(ofile)
            except OSError:
                pass
        sys.exit(1)

def run_gcc():
    args = sys.argv[1:]
    try:
        i = args.index('-o')
        global ofile
        ofile = args[i+1]
    except (ValueError, IndexError):
        pass

    try:
        proc = subprocess.Popen(args, stderr=subprocess.PIPE, universal_newlines=True)
        for line in proc.stderr:
            print(line, end='')
            interpret_warning(line)
        result = proc.wait()
    except OSError as e:
        result = e.errno
        if result == errno.ENOENT:
            print(args[0] + ':', e.strerror)
            print('Is your PATH set correctly?')
        else:
            print(' '.join(args), str(e))

    return result

if __name__ == '__main__':
    status = run_gcc()
    sys.exit(status)
