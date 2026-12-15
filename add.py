from dataclasses import dataclass
from typing import Optional, Tuple


@dataclass(frozen=True)
class TimeLimit:
    raw_value: str
    min_hours: Optional[float]
    max_hours: Optional[float]
    note: str = ""


# Ступені фізичного навантаження згідно з п. 4.9 та таблицями 1-4:
# "light"  -> легке
# "medium" -> середнє
# "heavy"  -> значне

# Таблиця 4: Гранично допустимий час перебування в ізолювальних ЗІЗОД, год
TABLE_4_ISOLATING_SCBA = {
    "isolating_scba_only": {
        "name": "Ізолювальний ЗІЗОД",
        "light": TimeLimit("3,00", 3.00, 3.00),
        "medium": TimeLimit("1,25", 1.25, 1.25),
        "heavy": TimeLimit("0,65", 0.65, 0.65),
    },
    "isolating_scba_with_isolating_skin_ppe": {
        "name": "Ізолювальний ЗІЗОД разом з ізолювальним ЗІЗ шкіри",
        "light": TimeLimit("3,00", 3.00, 3.00),
        "medium": TimeLimit("1,00", 1.00, 1.00),
        "heavy": TimeLimit("0,50", 0.50, 0.50),
    },
}

# Таблиця 1: Гранично допустимий час перебування у ЗІЗ (в тіні, безхмарно), год
# Примітка 1: за похмурої погоди термін збільшується на 20-30%.
# Примітка 2: відновлення теплового стану >= 1 год, кожен подальший цикл скорочується на 1/3.
TABLE_1_HEAT_SHADE = {
    "filter_mask_with_summer_filter_skin_ppe": {
        "name": "Фільтрувальний протигаз разом з літнім фільтрувальним ЗІЗ шкіри, захисними панчохами і рукавичками",
        10: {
            "light": TimeLimit("Не регламентується за тепловим станом організму", None, None),
            "medium": TimeLimit("Не регламентується за тепловим станом організму", None, None),
            "heavy": TimeLimit("Уточнити за коміркою таблиці 1", None, None),
        },
        20: {
            "light": TimeLimit("Уточнити за коміркою таблиці 1", None, None),
            "medium": TimeLimit("Уточнити за коміркою таблиці 1", None, None),
            "heavy": TimeLimit("1,5-2,0 (або 1,0 — звірити комірку)", 1.0, 2.0),
        },
        30: {
            "light": TimeLimit("Не регламентується за тепловим станом організму", None, None),
            "medium": TimeLimit("Уточнити за коміркою таблиці 1", None, None),
            "heavy": TimeLimit("1,0 (або 0,5 — звірити комірку)", 0.5, 1.0),
        },
        40: {
            "light": TimeLimit("Уточнити за коміркою таблиці 1", None, None),
            "medium": TimeLimit("1,0", 1.0, 1.0),
            "heavy": TimeLimit("0,5", 0.5, 0.5),
        },
    },
    "filter_mask_with_isolating_skin_ppe": {
        "name": "Фільтрувальний протигаз разом з ізолювальним ЗІЗ шкіри",
        10: {
            "light": TimeLimit("6,0-8,0", 6.0, 8.0),
            "medium": TimeLimit("4,0-5,0", 4.0, 5.0),
            "heavy": TimeLimit("3,0-5,0", 3.0, 5.0),
        },
        20: {
            "light": TimeLimit("2,0", 2.0, 2.0),
            "medium": TimeLimit("0,6", 0.6, 0.6),
            "heavy": TimeLimit("0,4-1,0 (звірити комірку)", 0.4, 1.0),
        },
        30: {
            "light": TimeLimit("0,5", 0.5, 0.5),
            "medium": TimeLimit("0,4", 0.4, 0.4),
            "heavy": TimeLimit("Уточнити за коміркою таблиці 1", None, None),
        },
        40: {
            "light": TimeLimit("0,7", 0.7, 0.7),
            "medium": TimeLimit("0,4", 0.4, 0.4),
            "heavy": TimeLimit("0,3", 0.3, 0.3),
        },
    },
    "respirator_only": {
        "name": "Респіратор",
        10: {w: TimeLimit("Не регламентується за тепловим станом організму", None, None) for w in ("light", "medium", "heavy")},
        20: {w: TimeLimit("Не регламентується за тепловим станом організму", None, None) for w in ("light", "medium", "heavy")},
        30: {w: TimeLimit("Не регламентується за тепловим станом організму", None, None) for w in ("light", "medium", "heavy")},
        40: {w: TimeLimit("Не регламентується за тепловим станом організму", None, None) for w in ("light", "medium", "heavy")},
    },
    "respirator_with_summer_filter_skin_ppe": {
        "name": "Респіратор разом з літнім фільтрувальним ЗІЗ шкіри",
        10: {w: TimeLimit("Не регламентується за тепловим станом організму", None, None) for w in ("light", "medium", "heavy")},
        20: {w: TimeLimit("Не регламентується за тепловим станом організму", None, None) for w in ("light", "medium", "heavy")},
        30: {
            "light": TimeLimit("3", 3.0, 3.0),
            "medium": TimeLimit("Не регламентується за тепловим станом організму", None, None),
            "heavy": TimeLimit("Не регламентується за тепловим станом організму", None, None),
        },
        40: {
            "light": TimeLimit("1,5", 1.5, 1.5),
            "medium": TimeLimit("0,8", 0.8, 0.8),
            "heavy": TimeLimit("Уточнити за коміркою таблиці 1", None, None),
        },
    },
}

# Таблиця 2: Під безпосереднім впливом сонячних променів (без вітру і опадів), год
TABLE_2_SUN = {
    "filter_mask_with_isolating_skin_ppe": {
        "name": "Фільтрувальний протигаз разом з ізолювальним ЗІЗ шкіри",
        "20_24": {
            "light": TimeLimit("1,5-2,0", 1.5, 2.0),
            "medium": TimeLimit("0,7-1,0", 0.7, 1.0),
            "heavy": TimeLimit("0,3-0,5", 0.3, 0.5),
        },
        "25_29": {
            "light": TimeLimit("1,0-1,5", 1.0, 1.5),
            "medium": TimeLimit("0,7-1,0", 0.7, 1.0),
            "heavy": TimeLimit("0,3-0,6", 0.3, 0.6),
        },
        "30_plus": {
            "light": TimeLimit("0,7-1,0", 0.7, 1.0),
            "medium": TimeLimit("0,3-0,6", 0.3, 0.6),
            "heavy": TimeLimit("0,2-0,3", 0.2, 0.3),
        },
    }
}

# Таблиця 3: За швидкості вітру 2 м/с для виключення загального переохолодження, год
# Примітка: у тексті PDF знаки мінуса для низьких температур потребують перевірки за схемою таблиці.
TABLE_3_COLD_WIND_2MS = {
    "filter_mask_with_winter_filter_skin_ppe_socks_gloves": {
        "name": "Фільтрувальний протигаз разом з зимовим фільтрувальним ЗІЗ шкіри, захисними панчохами і рукавичками",
        "values": {
            "light": TimeLimit("2,8", 2.8, 2.8),
            "medium": TimeLimit("1,5", 1.5, 1.5),
            "heavy": TimeLimit("0,5-0,7", 0.5, 0.7),
        },
    },
    "filter_mask_with_winter_filter_skin_ppe": {
        "name": "Фільтрувальний протигаз разом з зимовим фільтрувальним ЗІЗ шкіри",
        "values": {
            "light": TimeLimit("4,0", 4.0, 4.0),
            "medium": TimeLimit("1,5", 1.5, 1.5),
            "heavy": TimeLimit("0,6-0,8", 0.6, 0.8),
        },
    },
    "filter_mask_with_isolating_skin_ppe": {
        "name": "Фільтрувальний протигаз разом з ізолювальним ЗІЗ шкіри",
        "values": {
            "light": TimeLimit("7,0", 7.0, 7.0),
            "medium": TimeLimit("2,8", 2.8, 2.8),
            "heavy": TimeLimit("1,0-1,7", 1.0, 1.7),
        },
    },
}


def _select_temp_upper_bound_table1(temp_c: float) -> int:
    """Обирає стовпець таблиці 1 ('не більше ніж', °С: 10, 20, 30, 40)."""
    for bound in (10, 20, 30, 40):
        if temp_c <= bound:
            return bound
    return 40


def _select_sun_band(temp_c: float) -> Optional[str]:
    if 20.0 <= temp_c < 25.0:
        return "20_24"
    if 25.0 <= temp_c < 30.0:
        return "25_29"
    if temp_c >= 30.0:
        return "30_plus"
    return None


def calculate_ppe_time(
    ppe_key: str,
    temp_c: float,
    workload: str,
    condition: str = "table_1_shade",
    overcast: bool = False,
) -> dict:
    """
    Розраховує гранично допустимий час перебування у ЗІЗ (год) за таблицями 1-4.

    :param ppe_key: ключ комплекту ЗІЗОД + ЗІЗ шкіри
    :param temp_c: температура повітря, °C
    :param workload: 'light' | 'medium' | 'heavy'
    :param condition: 'table_1_shade' | 'table_2_sun' | 'table_3_cold' | 'table_4_isolating'
    :param overcast: чи похмура погода (для коригування за приміткою 1 до таблиці 1)
    """
    if workload not in ("light", "medium", "heavy"):
        raise ValueError("Невірний ступінь фізичного навантаження. Очікується: 'light', 'medium' або 'heavy'.")

    if condition == "table_4_isolating":
        if ppe_key not in TABLE_4_ISOLATING_SCBA:
            raise ValueError(f"Комплект '{ppe_key}' відсутній у таблиці 4.")
        entry = TABLE_4_ISOLATING_SCBA[ppe_key]
        limit = entry[workload]
        return {
            "table": "Таблиця 4",
            "ppe_name": entry["name"],
            "workload": workload,
            "temp_c": temp_c,
            "limit": limit,
        }

    if condition == "table_2_sun":
        if ppe_key not in TABLE_2_SUN:
            raise ValueError(f"Комплект '{ppe_key}' відсутній у таблиці 2.")
        band = _select_sun_band(temp_c)
        if band is None:
            return {
                "table": "Таблиця 2",
                "ppe_name": TABLE_2_SUN[ppe_key]["name"],
                "workload": workload,
                "temp_c": temp_c,
                "limit": TimeLimit("Температура поза діапазоном таблиці 2 (від 20 °C і вище)", None, None),
            }
        limit = TABLE_2_SUN[ppe_key][band][workload]
        return {
            "table": "Таблиця 2",
            "ppe_name": TABLE_2_SUN[ppe_key]["name"],
            "temp_band": band,
            "workload": workload,
            "temp_c": temp_c,
            "limit": limit,
        }

    if condition == "table_3_cold":
        if ppe_key not in TABLE_3_COLD_WIND_2MS:
            raise ValueError(f"Комплект '{ppe_key}' відсутній у таблиці 3.")
        entry = TABLE_3_COLD_WIND_2MS[ppe_key]
        limit = entry["values"][workload]
        return {
            "table": "Таблиця 3",
            "ppe_name": entry["name"],
            "workload": workload,
            "temp_c": temp_c,
            "limit": limit,
        }

    if condition == "table_1_shade":
        if ppe_key not in TABLE_1_HEAT_SHADE:
            raise ValueError(f"Комплект '{ppe_key}' відсутній у таблиці 1.")
        entry = TABLE_1_HEAT_SHADE[ppe_key]
        col = _select_temp_upper_bound_table1(temp_c)
        limit = entry[col][workload]

        adjusted_min = limit.min_hours * 1.2 if (overcast and limit.min_hours is not None) else limit.min_hours
        adjusted_max = limit.max_hours * 1.3 if (overcast and limit.max_hours is not None) else limit.max_hours

        return {
            "table": "Таблиця 1",
            "ppe_name": entry["name"],
            "temp_column_max_c": col,
            "workload": workload,
            "temp_c": temp_c,
            "overcast": overcast,
            "limit": limit,
            "overcast_adjusted_range_hours": (adjusted_min, adjusted_max) if overcast else None,
        }

    raise ValueError("Невідоме значення параметра 'condition'.")


if __name__ == "__main__":
    print(calculate_ppe_time("isolating_scba_with_isolating_skin_ppe", 22.0, "medium", condition="table_4_isolating"))
    print(calculate_ppe_time("filter_mask_with_isolating_skin_ppe", 26.0, "heavy", condition="table_2_sun"))
    print(calculate_ppe_time("filter_mask_with_isolating_skin_ppe", 35.0, "medium", condition="table_1_shade", overcast=False))
