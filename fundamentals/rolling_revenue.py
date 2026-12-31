from datetime import date


def rolling_average(daily: dict[date, int], window: int = 3) -> list[tuple[date, float]]:
    """
    `daily` maps a date to the units sold that day.

    Return (day, average) for EVERY calendar day from the earliest to the latest
    date in `daily`, oldest first.

    Rules
      * A day that is missing from `daily` sold 0 units.
      * The average for a day covers the last `window` calendar days, ending on
        that day (the day itself counts).
      * At the start there are fewer than `window` days of history. Average only
        the days that exist - do not pad with zeros before the first date.
      * Round each average to 2 decimals.
      * Empty input returns [].
    """
    raise NotImplementedError
