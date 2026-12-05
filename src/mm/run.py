from .agent import NaiveAgent
from .metrics import markouts, summary, volumes
from .sim import SimConfig, Simulator


def main() -> None:
    res = Simulator(SimConfig(seed=7)).run(NaiveAgent())
    print("== Naive baseline ==")
    for k, v in summary(res).items():
        print(f"{k:>18}: {v:,.2f}" if isinstance(v, float) else f"{k:>18}: {v}")
    print("volume by counterparty:", volumes(res))
    print("markout (ticks/unit, h=5):", {k: round(v, 3) for k, v in markouts(res).items()})


if __name__ == "__main__":
    main()