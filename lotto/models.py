from django.db import models


# 로또 회차 정보
class LottoRound(models.Model):
    # 회차 번호 (예: 1100회차)
    round_no = models.IntegerField(unique=True)
    # 추첨 날짜/시간
    draw_date = models.DateTimeField()
    # 당첨 번호 6개를 "1,2,3,4,5,6" 이런 식으로 저장
    winning_numbers = models.CharField(max_length=50, blank=True)
    # 보너스 번호 (없을 수도 있으니까 null/blank 허용)
    bonus_number = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.round_no}회차"


# 사용자가 구매한 로또 티켓
class Ticket(models.Model):
    # 어떤 회차의 복권인지 (외래키 FK)
    round = models.ForeignKey(LottoRound, on_delete=models.CASCADE, related_name="tickets")
    # 구매자 이름 (간단하게 문자열로만)
    buyer_name = models.CharField(max_length=50)
    # 자동/수동 여부
    is_auto = models.BooleanField(default=False)
    # 선택한 번호 6개를 "3,11,24,30,36,41" 형태로 저장
    numbers = models.CharField(max_length=50)
    # 구매 시각
    purchased_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.round.round_no}회차 - {self.buyer_name}"

    # "3,11,24,30,36,41" -> [3, 11, 24, 30, 36, 41]
    def numbers_list(self):
        return [int(x) for x in self.numbers.split(",")]

    # 당첨 등수 계산 (추첨이 안 된 경우 "추첨 전")
    def get_rank(self):
        if not self.round.winning_numbers:
            return "추첨 전"

        win_nums = [int(x) for x in self.round.winning_numbers.split(",")]
        bonus = self.round.bonus_number
        my = set(self.numbers_list())
        match_cnt = len(my & set(win_nums))

        if match_cnt == 6:
            return "1등"
        elif match_cnt == 5 and bonus in my:
            return "2등"
        elif match_cnt == 5:
            return "3등"
        elif match_cnt == 4:
            return "4등"
        elif match_cnt == 3:
            return "5등"
        else:
            return "꽝"
