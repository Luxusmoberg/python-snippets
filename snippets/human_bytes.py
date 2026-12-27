def human_bytes(n):
    for u in ('B', 'KB', 'MB', 'GB', 'TB'):
        if n < 1024:
            return f'{n:.1f} {u}'
        n /= 1024
    return f'{n:.1f} PB'

# revised 2026-08-25

# revised 2026-09-02

# revised 2026-09-10

# revised 2026-09-18

# revised 2026-09-26

# revised 2026-10-05

# revised 2026-10-13

# revised 2026-10-22

# revised 2026-10-31

# revised 2026-11-08

# revised 2026-11-16

# revised 2026-11-24

# revised 2026-12-02

# revised 2026-12-10

# revised 2026-12-19

# revised 2026-12-27
