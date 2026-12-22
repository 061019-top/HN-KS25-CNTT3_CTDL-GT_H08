class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def clear(self):
        self._items.clear()


class LichNhan:
    def __init__(self):
        self.ds_nhan = []
        self._lich_su = ArrayStack()
        self._lam_lai = ArrayStack()

    def dat_nhan(self, ma_don_giat):
        self.ds_nhan.append(ma_don_giat)
        self._lich_su.push(("dat", ma_don_giat))
        self._lam_lai.clear()
        return True

    def huy_nhan(self, ma_don_giat):
        if ma_don_giat not in self.ds_nhan:
            return False
        vi_tri = self.ds_nhan.index(ma_don_giat)
        ma_xoa_don = self.ds_nhan.pop(vi_tri)
        self._lich_su.push(("huy", ma_xoa_don, vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None
        truoc_do = self._lich_su.pop()
        thao_tac = truoc_do[0]
        ma_truoc_do = truoc_do[1]
        if thao_tac == "dat":
            self.ds_nhan.pop()
        elif thao_tac == "huy":
            vi_tri = truoc_do[2]
            self.ds_nhan.insert(vi_tri, ma_truoc_do)
        self._lam_lai.push(truoc_do)
        return ma_truoc_do

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None
        truoc_do = self._lam_lai.pop()
        thao_tac = truoc_do[0]
        ma_truoc_do = truoc_do[1]
        if thao_tac == "dat":
            self.ds_nhan.append(ma_truoc_do)
        elif thao_tac == "huy":
            vi_tri = truoc_do[2]
            self.ds_nhan.pop(vi_tri)
        self._lich_su.push(truoc_do)
        return ma_truoc_do