A, B = map(int, input().split())

# 初期状態：電源プラグが1つあり、未使用の差し込み口は1口
available_outlets = 1
tap_count = 0

# B口以上の未使用の差し込み口になるまで電源タップを追加
while available_outlets < B:
    # 電源タップ1つを使用（1口の差し込み口を消費）
    # A口の電源タップを挿すことで、A口増える
    # 差し込み口の変化：-1（使用）+ A（新規追加）= A - 1 増加
    available_outlets += A - 1
    tap_count += 1

print(tap_count)