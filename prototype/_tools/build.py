"""Rebuild axyourbody-prototype.html from s*/x* code.html.  Usage: python3 -I _tools/build.py [--stdout-check]"""
import json, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = ROOT; out = ROOT / "axyourbody-prototype.html"; shell = (ROOT / "_tools" / "shell.html").read_text()
SCREENS = [
 ("s01","S01","오늘","req","과업 1·2·5의 시작점. 몸 상태·먹은 것·운동을 한 번에 시작합니다.","앱을 연 날 중 오늘 화면에서 행동 하나로 이어진 비율 (목표 70% 이상)"),
 ("s02","S02","바쁜 주","req","바쁜 주로 표시하면 운동을 5분 루틴으로 바꾸고, 쉰 날을 실패로 표시하지 않습니다.","바쁜 주로 표시한 주 중 운동을 1회 이상 한 주의 비율 (목표 70% 이상)"),
 ("s03","S03","운동하기","req","오늘 가능한 시간에 맞는 루틴을 빨리 고릅니다.","화면에 들어온 뒤 루틴 시작까지 걸린 시간"),
 ("s04","S04","루틴 상세","req","영상 구성과 동작 확인 포인트를 보고 시작을 결정합니다.","상세를 본 뒤 [시작]을 누른 비율"),
 ("s05_1","S05","영상 따라 하기","req","끝까지 따라 하며 동작 확인 포인트를 봅니다.","루틴 완주율, 마지막 영상까지 (목표 80% 이상)"),
 ("s05_2","S05","영상 따라 하기 · 재생 실패","state","상태 화면: 영상을 못 불러오면 같은 부위의 다른 영상을 제안하고 진행률을 유지합니다.","대체 영상으로 이어간 비율"),
 ("s06","S06","운동 마치기","req","강도 느낌과 운동 뒤 통증을 남겨 다음 제안의 근거로 씁니다.","'어땠어요?' 입력 완료율"),
 ("s07","S07","다시 시작하기","req","쉰 기간과 몸 상태에 맞는 강도로 복귀합니다.","카드가 보인 뒤 7일 안에 운동을 2회 이상 한 비율"),
 ("s08","S08","오늘 몸 상태","req","잠·컨디션·통증을 빠르게 받아 강도의 근거로 씁니다.","체크를 끝내기까지 걸린 시간의 중앙값 (10초 이하)"),
 ("s09","S09","이번 주 · 운동 일정","req","계획이 무너져도 미룬 운동을 다른 날로 다시 잡습니다.","미룬 운동을 다른 날로 옮긴 비율"),
 ("s10","S10","이번 주 · 몸 변화","req","통증 변화를 먼저 보고 다음 주를 조정합니다.","본 뒤 24시간 안에 운동 일정을 고친 비율"),
 ("s11","S11","먹은 것 남기기","req","매번 검색하지 않고 자주 먹는 것으로 빠르게 남깁니다.","한 끼를 남기는 데 걸린 시간 (5초 이내)"),
 ("x02","X02","하루 보기","opt","이번 주에서 날짜를 눌러 지난날의 기록을 확인하고 바로잡습니다.","들어온 뒤 기록을 고치거나 더한 비율"),
 ("x03","X03","영상 검색","opt","아픈 부위·시간·종류로 영상을 바로 찾습니다.","검색 뒤 영상을 시작한 비율"),
 ("x04","X04","체중 재기","opt","같은 조건에서 체중을 재고 흐름만 봅니다.","같은 측정 조건으로 잰 비율"),
 ("x05","X05","내 정보","opt","목표와 통증 부위를 내 생활에 맞게 고칩니다.","목표·통증 부위를 바꾼 횟수 (월)"),
]
INJECT = """<style>html{scrollbar-width:none}::-webkit-scrollbar{display:none}</style>
<script>document.addEventListener('click',function(e){var g=e.target.closest('[data-goto]');if(g){e.preventDefault();var ev=new CustomEvent('proto-before-goto',{bubbles:true,cancelable:true});if(!g.dispatchEvent(ev))return;var d=g.getAttribute('data-goto-delay');d=d!=null?Number(d):(g.getAttribute('data-msg')?650:0);setTimeout(function(){parent.postMessage({type:'proto-goto',id:g.getAttribute('data-goto')},'*');},d);return;}var a=e.target.closest('[data-path]');if(a){e.preventDefault();e.stopPropagation();parent.postMessage({type:'proto-goto',path:a.getAttribute('data-path')},'*');return;}var h=e.target.closest('a[href="#"]');if(h)e.preventDefault();},true);</script>
"""
data = []
for sid, code, name, grp, purpose, metric in SCREENS:
    html = (src / sid / "code.html").read_text()
    assert "</head>" in html, sid
    html = html.replace("</head>", INJECT + "</head>", 1)
    data.append({"id": sid, "code": code, "name": name, "group": grp, "purpose": purpose, "metric": metric, "html": html})
payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
result = shell.replace("/*__SCREENS__*/[]", payload)
SCREEN_IDS = [s[0] for s in SCREENS]
if __name__ == "__main__":
    if "--stdout-check" in sys.argv:
        print("BUILD_STALE", int(not out.exists() or out.read_text() != result))
    else:
        out.write_text(result); print("BUILT", out.name, out.stat().st_size, "bytes")
