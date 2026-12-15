"""Phần 1 (AI-0): lịch khám trong ngày có Hoàn tác và Làm lại."""
from ctdl import LinkedStack


class LichKham:
    def __init__(self):
        self.ds_lich = []              # mã bệnh nhân theo thứ tự lượt khám
        self._lich_su = LinkedStack()  # thao tác đã làm, gần nhất ở đỉnh
        self._lam_lai = LinkedStack()  # thao tác vừa hoàn tác, chờ làm lại

    def dat_lich(self, ma_bn):
        """Thêm ma_bn vào cuối danh sách, ghi ("dat", ma_bn).
        Đã có trong danh sách thì báo ValueError("Bệnh nhân đã có lịch khám"), không ghi gì."""
        # HOAN_THIEN
        #Check ma_bn đã có trong danh sách chưa?
        if ma_bn in self.ds_lich:
            raise ValueError("Bệnh nhân đã có lịch khám")
        self.ds_lich.append(ma_bn)
        self._lich_su.push(("dat",ma_bn))
        self._lam_lai = LinkedStack()
        return True

    def huy_lich(self, ma_bn):
        """Bỏ ma_bn khỏi danh sách, ghi ("huy", ma_bn, vi_tri), trả True. Không có thì trả False."""
        # HOAN_THIEN
        for i in range (0, len(self.ds_lich)):
            if self.ds_lich[i] == ma_bn:
                self.ds_lich.remove(ma_bn)
                self._lich_su.push(("huy",ma_bn,i))
                self._lam_lai = LinkedStack()
                return True
        return False
        

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trước thao tác đó, đẩy thao tác vào _lam_lai, trả mã bệnh nhân.
        Không có thì trả None."""
        # HOAN_THIEN
        pass

    def lam_lai(self):
        """Làm lại thao tác ở đỉnh _lam_lai, ghi lại vào _lich_su, trả mã bệnh nhân. Không có thì trả None."""
        # HOAN_THIEN
        if not self._lam_lai:
            return None
        self._lich_su.push(self._lam_lai.pop())
        return self._lich_su.peek()
