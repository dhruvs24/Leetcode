def countResponseTimeRegressions(responseTimes):
    prev_sum = 0
    count = 0
    for i in range(len(responseTimes)):
        if i == 0:
            continue
        prev_sum += responseTimes[i-1]
        current_avg = prev_sum / i
        if responseTimes[i] > current_avg:
            count += 1
    return count