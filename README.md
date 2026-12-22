# DrSongCalc (Windows PC Edition)

**DrSongCalc**는 내과 임상 현장에서 인터넷 연결 없이 빠르게 사용할 수 있도록 제작된 **100% 오프라인 Windows 데스크톱 의학·날짜·수액 계산기**입니다.

* **버전**: v2.5 (`DrSong Calc`)
* **제작자**: 내과 송선생 (`EDUCERE Co., Ltd.`)
* **참고 문헌**: [MDCalc](https://www.google.com/search?q=https%3A%2F%2Fwww.mdcalc.com%2F), [GlobalRPH](https://globalrph.com/dilution/)
* **실행 환경**: Windows 10 / 11 (Python 표준 라이브러리 기반 독립 실행 `.exe`)

## 1. 기술 스택 및 설계 원칙

외부 패키지와 네트워크 의존성을 완전히 배제해 병원 폐쇄망 PC에서도 설치 직후 바로 실행되도록 설계했습니다.

| 구분 | 사용 기술 | 채택 이유 |
| :--- | :--- | :--- |
| 언어 / GUI | Python 3, `tkinter` / `ttk` | 외부 GUI 프레임워크 설치 없이 가볍고 빠른 네이티브 창 구현 |
| 내장 모듈 | `calendar`, `datetime`, `json`, `os`, `re`, `sys`, `ctypes`, `time`, `copy` | 외부 `pip` 의존성 Zero, 오프라인 100% 동작 |
| 실행 파일 빌드 | PyInstaller (`calc.spec`, `--onedir` 방식) | 빠른 초기 구동 속도 확보 및 `favicon.ico` 리소스 번들링 |
| 설치 마법사 | Inno Setup (`.iss` + `slides\slide1~4.bmp`) | `Program Files` 설치, 바탕화면·시작 메뉴 바로가기, 언인스톨러 자동 생성 |

## 2. 핵심 기능 및 코드 아키텍처 (`calc.py`)

단일 소스 파일(`calc.py`) 안에 데이터, UI 위젯, 트랜지션 엔진, 설정 영구 저장 로직을 모듈화해 관리합니다.

| 클래스 / 영역 | 역할 |
| :--- | :--- |
| `DateCalculatorApp` | 메인 윈도우, 좌측 드로어, 4종 테마 전환, 창 투명도(`-alpha`) 및 항상 위(`-topmost`), 런칭 애니메이션 총괄 |
| `SlidingTabView` | 기본 계산기 5개 탭(`일반`, `기간`, `N일 후`, `N일 전`, `의학`) 간 슬라이드 전환 |
| `ToggleSwitch` | `시작일부터 1일` / `시작일은 0일` 등 애니메이션 토글 스위치 위젯 |
| `MiniCalendar` | 날짜 선택용 팝업 미니 캘린더 (페이드 인/아웃 포함) |
| `SkeletonOverlay` | 모드 전환·초기 로드 시 화면 깜빡임을 완화하는 스켈레톤 오버레이 |
| `ICUCalculatorView` / `ICUDrugPanel` | 중환자실(ICU) 주사제 16종(가나다순) 양방향 `용량 ↔ 속도(mL/hr)` 계산, 병원별 조제 프리셋 저장, EMR 오더 복사 (Amiodarone은 `5% DW` 고정) |
| `IVDilutionView` / `DilutionDrugPanel` | 일반 주사제 희석 44종(가나다순, `철 수크로스` 포함) 체중·CrCl 기반 신기능 감량, 수액 제한 토글, EMR 오더 복사 |

### 탑재 계산기 및 테마

* **기본 계산기 (5탭)**: 일반 사칙연산, 기간 계산, N일 후, N일 전(`YYYY-MM-DD` 덮어쓰기 입력), 의학 계산기 7종(Cockcroft-Gault CrCl, 2021 CKD-EPI eGFR + KDIGO G1–G5, Adrogué-Madias Na 교정, 스테로이드 등가 용량, BMI & Mosteller BSA, FENa, TTKG)
* **4가지 컬러 테마 (`THEMES`)**:
  * `기본 블루` (`#2563EB`)
  * `핑크& 그레이` (Hallym Pink `#EA6176` + Gray `#727171`)
  * `미니홈피` (체크무늬 배경 + 스카이 틸 `#B4D9E4` + 오렌지 토글 `#F37321`)
  * `오렌지` (`#E86A28` + 다크 차콜 `#181A1F`)

### 사용자 설정 및 프리셋 영구 저장

`Program Files`에 설치되었을 때 관리자 권한 충돌을 막기 위해, 사용자 데이터는 Windows 사용자 프로필 폴더에 JSON으로 저장합니다 (`get_app_data_dir()`).

* 설정 파일: `%APPDATA%\DrSongCalc\settings.json` (테마, 창 투명도, 항상 위 상태 등)
* ICU 프리셋: `%APPDATA%\DrSongCalc\icu_presets.json` (병원별 앰플·수액 조성 커스텀 프리셋)

## 3. UI 트랜지션 및 모션 구현 방식

`tkinter`의 기본 정적 화면 전환 한계를 넘기 위해, `after()` 기반 시간 보간 헬퍼(`run_smooth_anim`)와 이징 함수(`ease_in_out_cubic`)를 직접 구현해 모든 주요 전환에 적용했습니다.

1. **Twitter iOS 스타일 런칭 애니메이션 (`_play_launch_animation`, 약 1.08초)**
   * 창 크기를 처음부터 최종 크기(`BASIC_SIZE`)와 위치로 고정해 Win32 리사이즈 떨림을 방지합니다.
   * 현재 테마 대표 색상의 풀스크린 `tk.Canvas` 오버레이를 최상단에 올립니다. 이때 `tk.Canvas.lift()`가 캔버스 내부 아이템 메서드(`tag_raise`)와 충돌하므로 반드시 `tk.Widget.lift(splash)`를 호출합니다.
   * **Phase 1 (0.22초)**: 창 전체 `-alpha` 값을 `0.0 → user_alpha`로 부드럽게 페이드인.
   * **Hold (0.18초) → Phase 2 (0.26초)**: 중앙 엠블럼(`_draw_launch_emblem`)이 살짝 수축(`1.0 → 0.74`)하며 예비 동작 연출.
   * **Phase 3 (0.42초)**: 엠블럼이 화면 밖으로 폭발적으로 확대(`0.74 → 12.0x`)되며 본체 UI를 자연스럽게 공개.
2. **좌측 내비게이션 드로어 (`_animate_drawer`)**: X 좌표를 보간해 좌측에서 부드럽게 슬라이드 인/아웃.
3. **탭 및 위젯 모션**: `SlidingTabView`(기본 계산기 5탭 전환), `ToggleSwitch._animate_to()`(노브 이동), `MiniCalendar.animate_fade_in()` / `animate_fade_out()`(달력 팝업 페이드).
4. **창 투명도 제어 (`_set_window_alpha`)**: 메인 창과 정보/팝업 창 투명도를 실시간 슬라이더로 조절하고 설정에 저장.

## 4. 이미지 및 빌드 리소스 구성

저장소 루트 폴더 기준 파일 구성은 다음과 같습니다.

```text
DrSongCalc/
├── README.md
├── Setup만들기.iss         # Inno Setup 설치 마법사 빌드 스크립트
├── calc.py                 # 메인 파이썬 소스코드
├── calc.spec               # PyInstaller 빌드 명세서
├── favicon.ico             # 실행 파일 및 창 타이틀바 아이콘 (16~128px 멀티 레이어 ICO)
├── slides/                 # Inno Setup 설치 마법사용 안내 슬라이드 (960×540, 24-bit RGB BMP)
│   ├── slide1.bmp
│   ├── slide2.bmp
│   ├── slide3.bmp
│   └── slide4.bmp
└── dist/
    └── calc/               # PyInstaller 빌드 결과물 (calc.exe + _internal/)
```

* **`favicon.ico`**: `calc.spec`의 `datas=[('favicon.ico', '.')]`와 `icon=['favicon.ico']` 양쪽에 지정해 Windows 탐색기 아이콘과 앱 실행 시 창 아이콘이 동일하게 표시됩니다.
* **설치 슬라이드 (`slide1.bmp` \~ `slide4.bmp`)**: Inno Setup 기본 위저드 이미지 규격에 맞춰 압축 없는 `960×540` RGB `.bmp` 포맷으로 준비해 설치 과정 중 주요 기능을 안내합니다.

## 5. EXE 컴파일 및 설치 파일 빌드 가이드

### Step 1. PyInstaller로 실행 파일(`calc.exe`) 빌드

사전에 Python과 PyInstaller(`pip install pyinstaller`)가 설치된 환경에서 작업 폴더로 이동한 뒤 `calc.spec`을 그대로 실행합니다.

```powershell
# 저장소를 내려받은 프로젝트 루트 폴더로 이동
cd <프로젝트_루트_폴더>
pyinstaller --clean calc.spec
```

* **`calc.spec` 핵심 옵션**:
  * `exclude_binaries=True` + `COLLECT(...)` (`--onedir` 모드): 단일 파일(`--onefile`) 대비 매 실행 시 임시 폴더 압축 해제 대기 시간이 없어 런칭 애니메이션이 즉각 시작됩니다.
  * `console=False`: 실행 시 검은색 CMD 콘솔 창을 숨깁니다.
  * `upx=False`: UPX 압축을 꺼서 Windows Defender 등 백신 오탐과 초기 로딩 지연을 예방합니다. *(선택 사항: 실행 파일 용량을 줄이려면 별도로 설치한 UPX 경로를 지정해 `calc.spec`에서 `upx=True`로 변경한 뒤 `pyinstaller --upx-dir=<UPX_경로> --clean calc.spec`으로 빌드할 수 있습니다.)*
* 빌드가 끝나면 `dist\calc\calc.exe`와 런타임 폴더 `dist\calc\_internal\`이 생성됩니다.

### Step 2. Inno Setup으로 설치 마법사(`DrSongCalc.exe`) 패키징

PyInstaller 빌드가 끝나면 Inno Setup Compiler에서 저장소 루트의 \*\*`Setup만들기.iss`\*\*를 열어 **Build → Compile** (`Ctrl + F9`)을 실행합니다. 완료되면 `OutputDir`에 지정한 출력 폴더에 최종 설치 파일 \*\*`DrSongCalc.exe`\*\*가 생성됩니다.

#### `Setup만들기.iss` 핵심 설정 요약

| 섹션 / 항목 | 설정값 | 역할 |
| :--- | :--- | :--- |
| `[Setup]` 앱 정보 | `DrSong Calc` v2.5, `EDUCERE Co., Ltd.` | 설치 마법사 타이틀, 제어판 프로그램 정보, 고유 `AppId` 등록 |
| 권한 및 호환성 | `PrivilegesRequired=lowest`, `x64compatible` | 관리자 권한이 없는 병원 PC에서도 설치 가능 (64비트 및 Windows 11 ARM64 호환) |
| UI 및 압축 | `WizardStyle=modern windows11`, `SolidCompression=yes` | Windows 11 모던 설치 UI 적용, 솔리드 압축으로 설치 파일 용량 최소화 |
| 언어 및 아이콘 | `English` / `Korean`, `SetupIconFile=favicon.ico` | 한국어·영어 설치 UI 지원 및 설치 파일 아이콘 적용 |
| `[Files]` 본체 | `dist\calc\calc.exe` + `dist\calc\_internal\*` | 실행 파일과 런타임 폴더를 `{app}` 및 `{app}\_internal`에 복사 |
| `[Files]` 슬라이드 | `slides\slide1~4.bmp` (`Flags: dontcopy`) | 설치 폴더에 남기지 않고 설치 중에만 `{tmp}` 임시 폴더로 추출해 표시 |
| `[Tasks]` / `[Run]` | `desktopicon` (기본 미체크), `postinstall` | 바탕화면 바로가기 선택 생성 및 설치 완료 후 즉시 실행 옵션 제공 |

#### 설치 중 16:9 기능 안내 슬라이드 쇼 (`[Code]` Pascal 스크립트)

설치 진행 화면(`InstallingPage`)에서 단순 프로그레스 바 대신 4장의 기능 소개 슬라이드가 자연스럽게 전환되도록 커스텀 Pascal 스크립트를 적용했습니다.

* **`InitializeWizard`**: `ExtractTemporaryFile`로 `slide1.bmp`\~`slide4.bmp`를 `{tmp}`에 추출한 뒤, `ProgressGauge` 하단 여백에 맞춰 **16:9 비율을 유지하며 중앙 정렬**된 `TBitmapImage` (`Stretch := True`)를 배치합니다.
* **`CurStepChanged (ssPostInstall)` + `HoldSlide`**: 설치 완료 직전 단계에서 100ms 단위로 프로그레스 바와 상태 문구를 부드럽게 갱신하며 총 11초간 4장의 슬라이드를 순차 표시합니다.
  1. **Slide 1 (`2.0초`, 15% → 35%)**: `DrSongCalc 핵심 엔진 구성 중...`
  2. **Slide 2 (`3.0초`, 35% → 60%)**: `중환자실(ICU) 지속주입 약물 데이터 불러오는 중...`
  3. **Slide 3 (`3.0초`, 60% → 85%)**: `주사제 희석 · 신기능 감량 프로토콜 최적화 중...`
  4. **Slide 4 (`3.0초`, 85% → 100%)**: `테마 및 오프라인 환경 마무리 중...`

> **다른 PC에서 빌드할 때 주의**: `Setup만들기.iss` 내부의 `OutputDir`, `SetupIconFile`, `[Files]` 항목이 특정 PC의 절대 경로로 지정되어 있다면, 클론한 저장소 기준으로 상대 경로(예: `OutputDir=output`, `SetupIconFile=favicon.ico`, `dist\calc\...`, `slides\...`)로 수정한 뒤 컴파일하면 어떤 PC에서도 동일하게 빌드됩니다.

### Step 3. GitHub Releases 배포 팁

완성된 설치 파일(`.exe`)은 용량이 크므로 일반 리포지토리 커밋 대신 GitHub 리포지토리 우측 **Releases → Create a new release**에서 태그(예: `v1.0.0`)를 만들고 설치 파일을 첨부하면 깔끔한 직접 다운로드 링크로 배포할 수 있습니다.