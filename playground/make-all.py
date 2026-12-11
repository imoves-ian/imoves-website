#!/usr/bin/env python3
"""Rebuild every generated Playground page. Run after changing shared.py, shared.css data files
(content/facts.json, member-benefits.json) or any page script, then run check.py."""
import subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = ['make-components.py', 'make-active-blasts.py', 'make-active-learning.py', 'make-dance.py',
           'make-pe.py', 'make-research.py', 'make-pricing.py', 'make-active-school.py', 'make-mats.py', 'make-training.py', 'make-about.py', 'make-davies.py', 'make-contact.py', 'make-legal.py', 'make-kh-articles.py', 'make-kh-hub.py', 'make-knowledge-hub.py', 'make-index.py', 'make-homepage.py']
for s in SCRIPTS:
    r = subprocess.run([sys.executable, os.path.join(HERE, s)], cwd=HERE)
    if r.returncode:
        sys.exit(f'{s} failed')
print('rebuilt', len(SCRIPTS), 'scripts')
