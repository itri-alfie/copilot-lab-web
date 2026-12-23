import csv
import sys

TEMP_MIN_C = 23
TEMP_MAX_C = 27
RH_MIN_PERCENT = 55
RH_MAX_PERCENT = 65
SENSOR_DISCONNECTED = -999


def load(p):
    """讀取 CSV 並回傳時間、溫度與濕度資料。"""
    d = []
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            d.append((r["time"], float(r["temp_c"]), float(r["rh"])))
    return d


def is_abnormal(temp_c, rh):
    """判斷溫度或濕度是否超出允許範圍。"""
    return not (
        TEMP_MIN_C <= temp_c <= TEMP_MAX_C
        and RH_MIN_PERCENT <= rh <= RH_MAX_PERCENT
    )


def summarize(d):
    """計算有效資料的平均值及異常筆數。"""
    valid = [
        x for x in d
        if x[1] != SENSOR_DISCONNECTED and x[2] != SENSOR_DISCONNECTED
    ]
    invalid = len(d) - len(valid)
    t = [x[1] for x in valid]
    h = [x[2] for x in valid]
    bad = sum(is_abnormal(x[1], x[2]) for x in valid)
    return {
        "n": len(valid),
        "invalid": invalid,
        "avg_t": sum(t) / len(t) if t else 0.0,
        "avg_h": sum(h) / len(h) if h else 0.0,
        "bad": bad,
    }


if __name__ == "__main__":
    s = summarize(load(sys.argv[1]))
    print("=== CH-03 環境試驗箱 記錄摘要 ===")
    print("有效筆數：%d" % s["n"])
    print("無效筆數：%d（-999，已排除）" % s["invalid"])
    print("溫度平均：%.2f °C" % s["avg_t"])
    print("濕度平均：%.2f %%RH" % s["avg_h"])
    print("異常筆數：%d" % s["bad"])
