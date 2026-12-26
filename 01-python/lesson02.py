def find_low_usage(npu_usage, threshold=50):
    alerts = {}
    for npu_id, usage in npu_usage.items():
        if usage < threshold:
            alerts[npu_id] = usage
    return alerts


if __name__ == "__main__":
    sample = {0: 95, 1: 88, 2: 92, 3: 0, 4: 85, 5: 0, 6: 90, 7: 45}
    result = find_low_usage(sample)
    print("低利用率卡", result)
    print("告警数量", len(result))
