from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("D01")
    q.enqueue("D02")
    q.enqueue("D03")

    assert q.roi_hang("D03") is True
    assert q.to_list() == ["D01", "D02"]
    assert q.size() == 2

    # Kiểm tra tail vẫn đúng sau khi xoá node cuối
    q.enqueue("D04")
    assert q.to_list() == ["D01", "D02", "D04"]


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("D01")
    q.enqueue("D02")

    assert q.roi_hang("D01") is True
    assert q.to_list() == ["D02"]
    assert q.size() == 1