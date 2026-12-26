import time


def retry(fn, n=3, delay=0.5):
    for i in range(n):
        try:
            return fn()
        except Exception:
            if i == n - 1:
                raise
            time.sleep(delay * (2 ** i))

# revised 2026-08-24

# revised 2026-09-01

# revised 2026-09-09

# revised 2026-09-17

# revised 2026-09-25

# revised 2026-10-03

# revised 2026-10-12

# revised 2026-10-20

# revised 2026-10-29

# revised 2026-11-07

# revised 2026-11-15

# revised 2026-11-23

# revised 2026-12-01

# revised 2026-12-09

# revised 2026-12-18

# revised 2026-12-26
