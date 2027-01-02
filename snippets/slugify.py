import re


def slugify(s):
    s = re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
    return s or 'untitled'

# revised 2026-08-23

# revised 2026-08-31

# revised 2026-09-08

# revised 2026-09-16

# revised 2026-09-24

# revised 2026-10-02

# revised 2026-10-11

# revised 2026-10-19

# revised 2026-10-28

# revised 2026-11-06

# revised 2026-11-14

# revised 2026-11-22

# revised 2026-11-30

# revised 2026-12-08

# revised 2026-12-17

# revised 2026-12-25

# revised 2027-01-02
