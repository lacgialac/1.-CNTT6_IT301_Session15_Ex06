def insertion_sort(scores):
    # Xếp tại chỗ list điểm uy tín tăng dần bằng Insertion sort.
    # Mỗi lượt: chèn phần tử thứ i vào đúng chỗ trong phần đã xếp bên trái.
    for i in range(1, len(scores)):
        key = scores[i]                         # B3: giữ giá trị đang chèn ra biến trước khi dịch
        j = i - 1
        while j >= 0 and scores[j] > key:       # B4: j >= 0 đứng trước để không đọc scores[-1]
            scores[j + 1] = scores[j]           # dịch phần tử lớn hơn sang phải một ô
            j -= 1
        scores[j + 1] = key                     # B5: đặt giá trị đang chèn vào ô trống


if __name__ == "__main__":
    scores = [78, 92, 85, 64, 97]
    insertion_sort(scores)
    print("Điểm uy tín tăng dần:", scores)
    board = [61, 70, 84, 90]
    board.append(55)
    insertion_sort(board)
    print("Bảng sau khi thêm shop mới 55 điểm:", board)
