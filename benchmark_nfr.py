import platform
import sys
import time
import timeit
import tracemalloc
from salon_service import SalonService

def main():
    service = SalonService()
    liczba_wywolan = 10000

    czasy = []
    for _ in range(liczba_wywolan):
        start = time.perf_counter()
        service.oblicz_rate(100000.0, 20000.0, 24)
        czasy.append(time.perf_counter() - start)

    czasy.sort()
    p95 = czasy[int(0.95 * liczba_wywolan) - 1]
    czas_max = czasy[-1]

    czas_calkowity = timeit.timeit(
        lambda: service.oblicz_rate(100000.0, 20000.0, 24),
        number=liczba_wywolan,
    )

    tracemalloc.start()
    for _ in range(liczba_wywolan):
        service.oblicz_rate(100000.0, 20000.0, 24)
    _, szczytowa_pamiec = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print("=== ŚRODOWISKO TESTOWE ===")
    print(f"System: {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Python: {sys.version.split()[0]}")
    print()
    print("=== WYNIKI TESTU NFR-01 (oblicz_rate) ===")
    print(f"Liczba wywołań: {liczba_wywolan}")
    print(f"95. percentyl (p95): {p95:.6f} s ({p95 * 1000:.4f} ms)")
    print(f"Maksymalny czas 1 wywołania: {czas_max:.6f} s ({czas_max * 1000:.4f} ms)")
    print(f"Łączny czas {liczba_wywolan} wywołań (timeit): {czas_calkowity:.4f} s")
    print(f"Szczytowe zużycie pamięci (tracemalloc): {szczytowa_pamiec / 1024:.2f} KB")
    print(f"NFR-01 (p95 < 2.0 s): {'SPEŁNIONE' if p95 < 2.0 else 'NIESPEŁNIONE'}")


if __name__ == "__main__":
    main()