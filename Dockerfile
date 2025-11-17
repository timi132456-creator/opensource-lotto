# 1. 파이썬이 설치된 기본 이미지 사용
FROM python:3.12-slim

# 2. 파이썬 설정: .pyc 안 만들기, 출력 버퍼링 끄기
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. 컨테이너 안에서 작업할 디렉토리
WORKDIR /app

# 4. 필요한 라이브러리 먼저 설치
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. 프로젝트 소스 전체 복사
COPY . .

# 6. 컨테이너가 열어줄 포트
EXPOSE 8000

# 7. 장고 개발 서버 실행
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]