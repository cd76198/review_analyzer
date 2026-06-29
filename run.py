import argparse
import sys
import os
import requests

# 프로젝트 루트 경로를 sys.path에 추가하여 패키지 임포트 문제 해결
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Windows CP949 인코딩 에러 방지용
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

def init_db():
    from database.connection import create_tables
    create_tables()
    print("✅ DB 초기화 완료")

def run_api():
    import uvicorn
    print("🚀 API 서버를 시작합니다 (http://localhost:8000)")
    uvicorn.run("api.main:app", host="127.0.0.1", port=8000, reload=False)

def run_ui():
    import subprocess
    print("🎨 UI 서버를 시작합니다 (http://localhost:8501)")
    subprocess.run([sys.executable, "-m", "streamlit", "run", "ui/dashboard.py"])

def load_demo(analyze=False):
    print("데이터 로드를 시작합니다...")
    if analyze:
        try:
            res = requests.post("http://localhost:8000/dev/load-demo")
            if res.status_code == 200:
                print("✅ 30개 샘플 데이터 로드 및 분석 완료!")
            else:
                print("❌ 오류 발생:", res.text)
        except Exception as e:
            print(f"❌ API 서버 연결 실패: {e}")
            print("API 서버가 실행 중인지 확인해주세요 (python run.py --api)")
    else:
        # Load directly without hitting API if analyze=False
        from sample_data import get_sample_data
        from database.crud import create_review
        samples = get_sample_data()
        for sample in samples:
            create_review(sample["content"], source=f"demo:{sample['game']}:{sample['category']}")
        print(f"✅ {len(samples)}개 샘플 리뷰 로드 완료 (분석 제외)")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Review Analyzer Runner")
    parser.add_argument("--init", action="store_true", help="DB 초기화")
    parser.add_argument("--demo", action="store_true", help="샘플 데이터 로드")
    parser.add_argument("--analyze", action="store_true", help="샘플 데이터와 함께 분석 수행")
    parser.add_argument("--api", action="store_true", help="API 서버 실행")
    parser.add_argument("--ui", action="store_true", help="UI 서버 실행")
    parser.add_argument("--all", action="store_true", help="모든 서버(API, UI) 실행 (권장하지 않음, 개별 터미널 사용 권장)")
    
    args = parser.parse_args()
    
    if args.init:
        init_db()
        
    if args.demo:
        load_demo(analyze=args.analyze)
        
    if args.api:
        run_api()
        
    if args.ui:
        run_ui()
        
    if args.all:
        print("⚠️ 주의: 교육과정 가이드에 따라 터미널을 각각 띄워 --api 와 --ui 를 따로 실행하는 것을 권장합니다.")
        import threading
        t1 = threading.Thread(target=run_api)
        t1.start()
        run_ui()
        
    if not any(vars(args).values()):
        parser.print_help()
