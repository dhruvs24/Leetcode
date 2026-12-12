def hourglassSum(arr):
    max_sum = float('-inf')
    for i in range(0, 4):
        for j in range(0, 4):
            hourglass = (arr[i][j] + arr[i][j+1] + arr[i][j+2] + arr[i+1][j+1]
            + arr[i+2][j] + arr[i+2][j+1] + arr[i+2][j+2])
            max_sum = max(hourglass, max_sum)
    return max_sum