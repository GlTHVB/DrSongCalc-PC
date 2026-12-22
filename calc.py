import tkinter as tk
from tkinter import ttk, messagebox
import calendar
from datetime import timedelta, date
import copy
import json
import os
import re
import sys
import ctypes
import time


# ==============================================================================
# 공통 테마 & 유틸리티
# ==============================================================================
FONT_FAMILY = "Malgun Gothic"

THEMES = {
    "blue": {
        "name": "기본 블루",
        "subtitle": "클래식 블루",
        "swatch": "#2563EB",
        "swatch2": "#EFF6FF",
        "colors": {
            "alpha": 1.0,
            "grid_bg": None,
            "grid_line": None,
            "shell_border": "#E2E8F0",
            "bg": "#F4F6F9",
            "card": "#FFFFFF",
            "border": "#E2E8F0",
            "border_strong": "#CBD5E1",
            "primary": "#2563EB",
            "primary_hover": "#1D4ED8",
            "primary_soft": "#EFF6FF",
            "primary_soft_hover": "#DBEAFE",
            "primary_border": "#BFDBFE",
            "secondary": "#F8FAFC",
            "secondary_hover": "#E2E8F0",
            "text": "#1E293B",
            "text_muted": "#64748B",
            "text_light": "#94A3B8",
            "danger": "#DC2626",
            "danger_soft": "#FEF2F2",
            "warning": "#D97706",
            "warning_soft": "#FFFBEB",
            "success": "#16A34A",
            "success_soft": "#F0FDF4",
            "purple": "#7C3AED",
            "calc_op": "#EFF6FF",
            "calc_op_hover": "#DBEAFE",
            "calc_num_hover": "#F1F5F9",
            "skeleton": "#E2E8F0",
            "skeleton_soft": "#F1F5F9",
            "tab_bar": "#E2E8F0",
            "tab_hover": "#CBD5E1",
            "tab_active_bg": "#2563EB",
            "tab_active_fg": "#FFFFFF",
            "tab_active_hover": "#1D4ED8",
            "tab_inactive_bg": "#E2E8F0",
            "tab_inactive_fg": "#64748B",
            "tab_inactive_hover": "#CBD5E1",
            "tab_inactive_hover_fg": "#1E293B",
            "drawer_bg": "#F8FAFC",
            "toggle_on": "#2563EB",
            "toggle_off": "#CBD5E1",
            "saturday": "#2563EB",
        },
    },
    "rose": {
        "name": "핑크& 그레이",
        "subtitle": "한림 핑크·그레이",
        "swatch": "#EA6176",
        "swatch2": "#727171",
        "colors": {
            "alpha": 1.0,
            "grid_bg": None,
            "grid_line": None,
            "shell_border": "#E3E3E3",
            "bg": "#FAFAFA",
            "card": "#FFFFFF",
            "border": "#E3E3E3",
            "border_strong": "#C7C6C6",
            "primary": "#EA6176",
            "primary_hover": "#D64D63",
            "primary_soft": "#FEF2F4",
            "primary_soft_hover": "#FDE3E8",
            "primary_border": "#F7C6CE",
            "secondary": "#F3F3F3",
            "secondary_hover": "#E6E6E6",
            "text": "#2E2D2D",
            "text_muted": "#727171",
            "text_light": "#9B9A9A",
            "danger": "#D64550",
            "danger_soft": "#FDF2F3",
            "warning": "#C27218",
            "warning_soft": "#FCF7EE",
            "success": "#2D8A61",
            "success_soft": "#F1F9F5",
            "purple": "#727171",
            "calc_op": "#FEF2F4",
            "calc_op_hover": "#FDE3E8",
            "calc_num_hover": "#F3F3F3",
            "skeleton": "#E6E6E6",
            "skeleton_soft": "#F3F3F3",
            "tab_bar": "#EEEEEE",
            "tab_hover": "#E2E1E1",
            "tab_active_bg": "#EA6176",
            "tab_active_fg": "#FFFFFF",
            "tab_active_hover": "#D64D63",
            "tab_inactive_bg": "#EEEEEE",
            "tab_inactive_fg": "#727171",
            "tab_inactive_hover": "#E2E1E1",
            "tab_inactive_hover_fg": "#2E2D2D",
            "drawer_bg": "#F7F7F7",
            "toggle_on": "#EA6176",
            "toggle_off": "#C7C6C6",
            "saturday": "#EA6176",
        },
    },
    "cyworld": {
        "name": "미니홈피",
        "subtitle": "싸이월드 감성",
        "swatch": "#238DB5",
        "swatch2": "#9FA4A9",
        "colors": {
            "alpha": 1.0,
            "grid_bg": "#9FA4A9",
            "grid_line": "#B5BABF",
            "shell_border": "#7DA3B0",
            "bg": "#B4D9E4",
            "card": "#FFFFFF",
            "border": "#A9C4CE",
            "border_strong": "#86ACB9",
            "primary": "#238DB5",
            "primary_hover": "#1A7396",
            "primary_soft": "#EBF6FA",
            "primary_soft_hover": "#D8EEF6",
            "primary_border": "#96C5D7",
            "secondary": "#F4F9FB",
            "secondary_hover": "#E1EFF4",
            "text": "#26333A",
            "text_muted": "#4F6671",
            "text_light": "#78909B",
            "danger": "#D94336",
            "danger_soft": "#FEF2F2",
            "warning": "#E06612",
            "warning_soft": "#FFF5EC",
            "success": "#228B5B",
            "success_soft": "#EEF9F3",
            "purple": "#F37321",
            "calc_op": "#FFF4EB",
            "calc_op_hover": "#FDE6D4",
            "calc_num_hover": "#F2F8FA",
            "skeleton": "#CEE4EC",
            "skeleton_soft": "#E5F2F6",
            "tab_bar": "#B4D9E4",
            "tab_hover": "#9AC8D6",
            "tab_active_bg": "#FFFFFF",
            "tab_active_fg": "#22313A",
            "tab_active_hover": "#F4F9FB",
            "tab_inactive_bg": "#238DB5",
            "tab_inactive_fg": "#FFFFFF",
            "tab_inactive_hover": "#1B7496",
            "tab_inactive_hover_fg": "#FFFFFF",
            "drawer_bg": "#F5FAFC",
            "toggle_on": "#F37321",
            "toggle_off": "#8FAEB9",
            "saturday": "#238DB5",
        },
    },
    "orange": {
        "name": "오렌지",
        "subtitle": "오렌지·블랙",
        "swatch": "#E86A28",
        "swatch2": "#181A1F",
        "colors": {
            "alpha": 1.0,
            "grid_bg": None,
            "grid_line": None,
            "shell_border": "#E2E2E2",
            "bg": "#FAFAFA",
            "card": "#FFFFFF",
            "border": "#E2E2E2",
            "border_strong": "#C8C8C8",
            "primary": "#E86A28",
            "primary_hover": "#D1581A",
            "primary_soft": "#FFF4EC",
            "primary_soft_hover": "#FDE6D6",
            "primary_border": "#F5C8A8",
            "secondary": "#F3F3F3",
            "secondary_hover": "#E6E6E6",
            "text": "#181A1F",
            "text_muted": "#4B5058",
            "text_light": "#7D828A",
            "danger": "#D63B2F",
            "danger_soft": "#FEF2F2",
            "warning": "#C8640A",
            "warning_soft": "#FFF6EC",
            "success": "#237A4B",
            "success_soft": "#F0F9F4",
            "purple": "#23272E",
            "calc_op": "#FFF4EC",
            "calc_op_hover": "#FDE4D1",
            "calc_num_hover": "#F3F3F3",
            "skeleton": "#E8E8E8",
            "skeleton_soft": "#F4F4F4",
            "tab_bar": "#EEEEEE",
            "tab_hover": "#E2E2E2",
            "tab_active_bg": "#E86A28",
            "tab_active_fg": "#FFFFFF",
            "tab_active_hover": "#D1581A",
            "tab_inactive_bg": "#EEEEEE",
            "tab_inactive_fg": "#181A1F",
            "tab_inactive_hover": "#E2E2E2",
            "tab_inactive_hover_fg": "#181A1F",
            "drawer_bg": "#F7F7F7",
            "toggle_on": "#E86A28",
            "toggle_off": "#C8C8C8",
            "saturday": "#E86A28",
        },
    },
}

DEFAULT_THEME_KEY = "blue"
COLORS = dict(THEMES[DEFAULT_THEME_KEY]["colors"])


# ==============================================================================
# 중환자실(ICU) 지속주입 약물 국내 표준 프리셋 (사용자별 커스텀 저장 지원)
# ==============================================================================
DEFAULT_ICU_DRUGS = [
    {
        "id": "norepinephrine",
        "name": "노르에피네프린",
        "eng": "Norepinephrine",
        "category": "승압제",
        "amp_dose": 4.0,
        "amp_unit": "mg",
        "amp_vol": 4.0,
        "amp_count": 4,
        "fluid_name": "5% DW",
        "fluid_vol": 500.0,
        "mix_mode": "subtract",
        "rate_unit": "mcg/kg/min",
        "weight_based": True,
        "min_dose": 0.05,
        "start_dose": 0.1,
        "max_dose": 3.0,
        "step": 0.05,
        "note": "패혈성 쇼크 1차 승압제 (국내 표준: 4mg/4mL 또는 8mg/8mL)",
    },
    {
        "id": "vasopressin",
        "name": "바소프레신",
        "eng": "Vasopressin",
        "category": "승압제",
        "amp_dose": 20.0,
        "amp_unit": "U",
        "amp_vol": 1.0,
        "amp_count": 2,
        "fluid_name": "NS",
        "fluid_vol": 100.0,
        "mix_mode": "subtract",
        "rate_unit": "U/min",
        "weight_based": False,
        "min_dose": 0.01,
        "start_dose": 0.03,
        "max_dose": 0.04,
        "step": 0.01,
        "note": "패혈성 쇼크 2차 승압제 (보통 0.03 U/min 고정 투여)",
    },
    {
        "id": "epinephrine",
        "name": "에피네프린",
        "eng": "Epinephrine",
        "category": "승압제",
        "amp_dose": 1.0,
        "amp_unit": "mg",
        "amp_vol": 1.0,
        "amp_count": 4,
        "fluid_name": "5% DW",
        "fluid_vol": 250.0,
        "mix_mode": "subtract",
        "rate_unit": "mcg/kg/min",
        "weight_based": True,
        "min_dose": 0.01,
        "start_dose": 0.05,
        "max_dose": 1.0,
        "step": 0.02,
        "note": "아나필락시스 · 불응성 쇼크 · 서맥",
    },
    {
        "id": "dobutamine",
        "name": "도부타민",
        "eng": "Dobutamine",
        "category": "승압제",
        "amp_dose": 250.0,
        "amp_unit": "mg",
        "amp_vol": 5.0,
        "amp_count": 2,
        "fluid_name": "5% DW",
        "fluid_vol": 500.0,
        "mix_mode": "subtract",
        "rate_unit": "mcg/kg/min",
        "weight_based": True,
        "min_dose": 2.0,
        "start_dose": 5.0,
        "max_dose": 20.0,
        "step": 1.0,
        "note": "심인성 쇼크 · 저심박출량 강심제",
    },
    {
        "id": "dopamine",
        "name": "도파민",
        "eng": "Dopamine",
        "category": "승압제",
        "amp_dose": 200.0,
        "amp_unit": "mg",
        "amp_vol": 5.0,
        "amp_count": 2,
        "fluid_name": "5% DW",
        "fluid_vol": 500.0,
        "mix_mode": "subtract",
        "rate_unit": "mcg/kg/min",
        "weight_based": True,
        "min_dose": 2.0,
        "start_dose": 5.0,
        "max_dose": 20.0,
        "step": 1.0,
        "note": "서맥 동반 저혈압 (프리믹스 400mg/200mL 등은 제형 직접 수정)",
    },
    {
        "id": "dexmedetomidine",
        "name": "덱스메데토미딘",
        "eng": "Dexmedetomidine (Precedex)",
        "category": "진정·진통",
        "amp_dose": 200.0,
        "amp_unit": "mcg",
        "amp_vol": 2.0,
        "amp_count": 1,
        "fluid_name": "NS",
        "fluid_vol": 50.0,
        "mix_mode": "subtract",
        "rate_unit": "mcg/kg/hr",
        "weight_based": True,
        "min_dose": 0.2,
        "start_dose": 0.4,
        "max_dose": 1.4,
        "step": 0.1,
        "note": "호흡억제 적은 ICU 진정제 (표준 농도 4 mcg/mL)",
    },
    {
        "id": "remifentanil",
        "name": "레미펜타닐",
        "eng": "Remifentanil (Ultiva)",
        "category": "진정·진통",
        "amp_dose": 5.0,
        "amp_unit": "mg",
        "amp_vol": 5.0,
        "amp_count": 1,
        "fluid_name": "NS",
        "fluid_vol": 50.0,
        "mix_mode": "subtract",
        "rate_unit": "mcg/kg/hr",
        "weight_based": True,
        "min_dose": 1.5,
        "start_dose": 3.0,
        "max_dose": 12.0,
        "step": 0.5,
        "note": "초단시간 작용 아편유사 진통제 (표준 농도 100 mcg/mL)",
    },
    {
        "id": "propofol",
        "name": "프로포폴 1%",
        "eng": "Propofol 1%",
        "category": "진정·진통",
        "amp_dose": 500.0,
        "amp_unit": "mg",
        "amp_vol": 50.0,
        "amp_count": 1,
        "fluid_name": "원액",
        "fluid_vol": 0.0,
        "mix_mode": "undiluted",
        "rate_unit": "mg/kg/hr",
        "weight_based": True,
        "min_dose": 0.3,
        "start_dose": 1.0,
        "max_dose": 4.0,
        "step": 0.2,
        "note": "원액 그대로 지속주입 (1% = 10 mg/mL, 12시간마다 라인 교체)",
    },
    {
        "id": "midazolam",
        "name": "미다졸람",
        "eng": "Midazolam",
        "category": "진정·진통",
        "amp_dose": 15.0,
        "amp_unit": "mg",
        "amp_vol": 3.0,
        "amp_count": 3,
        "fluid_name": "NS",
        "fluid_vol": 50.0,
        "mix_mode": "subtract",
        "rate_unit": "mg/hr",
        "weight_based": False,
        "min_dose": 1.0,
        "start_dose": 2.0,
        "max_dose": 10.0,
        "step": 0.5,
        "note": "벤조디아제핀계 진정제 (신기능 저하 시 축적 주의)",
    },
    {
        "id": "fentanyl",
        "name": "펜타닐",
        "eng": "Fentanyl",
        "category": "진정·진통",
        "amp_dose": 500.0,
        "amp_unit": "mcg",
        "amp_vol": 10.0,
        "amp_count": 2,
        "fluid_name": "NS",
        "fluid_vol": 100.0,
        "mix_mode": "subtract",
        "rate_unit": "mcg/hr",
        "weight_based": False,
        "min_dose": 25.0,
        "start_dose": 50.0,
        "max_dose": 200.0,
        "step": 10.0,
        "note": "ICU 표준 진통제 (표준 농도 10 mcg/mL)",
    },
    {
        "id": "nicardipine",
        "name": "니카르디핀",
        "eng": "Nicardipine (Perdipine)",
        "category": "심혈관",
        "amp_dose": 10.0,
        "amp_unit": "mg",
        "amp_vol": 10.0,
        "amp_count": 5,
        "fluid_name": "5% DW",
        "fluid_vol": 250.0,
        "mix_mode": "subtract",
        "rate_unit": "mg/hr",
        "weight_based": False,
        "min_dose": 2.5,
        "start_dose": 5.0,
        "max_dose": 15.0,
        "step": 1.0,
        "note": "고혈압 응급 · 뇌출혈 혈압 조절 (표준 농도 0.2 mg/mL)",
    },
    {
        "id": "nitroglycerin",
        "name": "니트로글리세린",
        "eng": "Nitroglycerin (NTG)",
        "category": "심혈관",
        "amp_dose": 50.0,
        "amp_unit": "mg",
        "amp_vol": 10.0,
        "amp_count": 1,
        "fluid_name": "5% DW",
        "fluid_vol": 250.0,
        "mix_mode": "subtract",
        "rate_unit": "mcg/min",
        "weight_based": False,
        "min_dose": 5.0,
        "start_dose": 10.0,
        "max_dose": 200.0,
        "step": 5.0,
        "note": "급성 폐부종 · 협심증 · 혈압 조절 (비흡착 라인 권장)",
    },
    {
        "id": "amiodarone",
        "name": "아미오다론",
        "eng": "Amiodarone",
        "category": "심혈관",
        "amp_dose": 150.0,
        "amp_unit": "mg",
        "amp_vol": 3.0,
        "amp_count": 6,
        "fluid_name": "5% DW",
        "locked_fluid": "5% DW",
        "fluid_vol": 500.0,
        "mix_mode": "subtract",
        "rate_unit": "mg/min",
        "weight_based": False,
        "min_dose": 0.5,
        "start_dose": 1.0,
        "max_dose": 1.0,
        "step": 0.5,
        "note": "⚠ 5% DW 전용 (NS 침전·불안정) · 1 mg/min 6시간 → 0.5 mg/min 18시간",
    },
    {
        "id": "insulin",
        "name": "인슐린",
        "eng": "Regular Insulin (RI)",
        "display_eng": "Regular Insulin",
        "category": "혈당·기타",
        "amp_dose": 100.0,
        "amp_unit": "U",
        "amp_vol": 1.0,
        "amp_count": 1,
        "fluid_name": "NS",
        "fluid_vol": 100.0,
        "mix_mode": "subtract",
        "rate_unit": "U/hr",
        "weight_based": False,
        "min_dose": 0.5,
        "start_dose": 2.0,
        "max_dose": 20.0,
        "step": 0.5,
        "note": "ICU 혈당 관리 · DKA/HHS (표준 농도 1 U/mL)",
    },
    {
        "id": "furosemide",
        "name": "푸로세미드",
        "eng": "Furosemide (Lasix)",
        "category": "혈당·기타",
        "amp_dose": 20.0,
        "amp_unit": "mg",
        "amp_vol": 2.0,
        "amp_count": 5,
        "fluid_name": "NS",
        "fluid_vol": 100.0,
        "mix_mode": "subtract",
        "rate_unit": "mg/hr",
        "weight_based": False,
        "min_dose": 2.0,
        "start_dose": 5.0,
        "max_dose": 40.0,
        "step": 1.0,
        "note": "체액 과부하 지속주입 이뇨 (표준 농도 1 mg/mL)",
    },
    {
        "id": "heparin",
        "name": "미분획 헤파린",
        "eng": "Unfractionated Heparin (UFH)",
        "display_eng": "UFH",
        "category": "혈당·기타",
        "amp_dose": 25000.0,
        "amp_unit": "U",
        "amp_vol": 5.0,
        "amp_count": 1,
        "fluid_name": "5% DW",
        "fluid_vol": 500.0,
        "mix_mode": "subtract",
        "rate_unit": "U/hr",
        "weight_based": False,
        "min_dose": 500.0,
        "start_dose": 1000.0,
        "max_dose": 2500.0,
        "step": 100.0,
        "note": "항응고 지속주입 (표준 농도 50 U/mL, aPTT 추적)",
    },
]


def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


def get_app_data_dir():
    """Program Files 설치 환경에서도 쓰기 가능한 사용자 설정 폴더를 반환합니다."""
    appdata = os.environ.get("APPDATA")
    if appdata:
        folder = os.path.join(appdata, "DrSongCalc")
    else:
        folder = os.path.join(os.path.expanduser("~"), ".drsong_calc")
    os.makedirs(folder, exist_ok=True)
    return folder


def get_presets_file_path():
    return os.path.join(get_app_data_dir(), "icu_presets.json")


def get_settings_file_path():
    return os.path.join(get_app_data_dir(), "settings.json")


def load_user_settings():
    path = get_settings_file_path()
    if not os.path.exists(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def save_user_settings(settings_dict):
    path = get_settings_file_path()
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(settings_dict, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


def load_user_icu_presets():
    path = get_presets_file_path()
    if not os.path.exists(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def save_user_icu_presets(presets_dict):
    path = get_presets_file_path()
    with open(path, "w", encoding="utf-8") as f:
        json.dump(presets_dict, f, ensure_ascii=False, indent=2)


def calculate_ckd_epi_2021(age, cr_mg_dl, is_female):
    """2021 CKD-EPI Creatinine equation (race-free, Inker et al. NEJM 2021)."""
    kappa = 0.7 if is_female else 0.9
    alpha = -0.241 if is_female else -0.302
    sex_factor = 1.012 if is_female else 1.0
    ratio = cr_mg_dl / kappa
    return (
        142.0
        * (min(ratio, 1.0) ** alpha)
        * (max(ratio, 1.0) ** -1.200)
        * (0.9938 ** age)
        * sex_factor
    )


def get_kdigo_stage(egfr):
    """KDIGO GFR categories with Korean label and semantic color."""
    if egfr >= 90:
        return "G1 (정상 또는 높음)", "#16A34A"
    elif egfr >= 60:
        return "G2 (경도 감소)", COLORS["saturday"]
    elif egfr >= 45:
        return "G3a (경도~중등도 감소)", "#D97706"
    elif egfr >= 30:
        return "G3b (중등도~중증 감소)", "#EA580C"
    elif egfr >= 15:
        return "G4 (중증 감소)", "#DC2626"
    else:
        return "G5 (신부전)", "#991B1B"




# ==============================================================================
# 주사제 희석 · 처방 계산기 데이터 (IV Dilution, 총 44종 · 체중/신기능/적응증 자동 계산)
# ==============================================================================
DEFAULT_DILUTION_DRUGS = [
    # ======================== 항생제 (17종) ========================
    {
        "id": "tmp_smx", "name": "TMP-SMX", "eng": "Trimethoprim-Sulfamethoxazole", "brand": "박트림 / 셉트린",
        "category": "항생제", "diluent": "5% DW 전용", "diluent_warn": True,
        "calc_type": "tmp_smx", "uses_weight": True, "uses_crcl": True, "has_restrict": True,
        "scenarios": [
            {"label": "PCP 폐렴 (TMP 15 mg/kg/day, q6h)", "mg_kg_day": 15.0, "freq": 4, "interval": "q6h"},
            {"label": "PCP 중증 (TMP 20 mg/kg/day, q6h)", "mg_kg_day": 20.0, "freq": 4, "interval": "q6h"},
            {"label": "일반 중증감염 (TMP 10 mg/kg/day, q8h)", "mg_kg_day": 10.0, "freq": 3, "interval": "q8h"},
            {"label": "일반 요로/경증 (TMP 8 mg/kg/day, q12h)", "mg_kg_day": 8.0, "freq": 2, "interval": "q12h"},
        ],
        "caution": "5% DW 전용 · 냉장금지(침전). 1Amp(TMP 80mg/5mL)당 125mL(6h 안정), 수액제한 시 75mL(2h 안정). CrCl 15~30은 50% 감량.",
    },
    {
        "id": "vancomycin", "name": "반코마이신", "eng": "Vancomycin", "brand": "반코마이신",
        "category": "항생제", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "vancomycin", "uses_weight": True, "uses_crcl": True, "has_restrict": True,
        "scenarios": [
            {"label": "표준 유지 (15 mg/kg)", "mg_kg": 15.0, "max_dose": 2000.0},
            {"label": "중증 / Loading (20~25 mg/kg)", "mg_kg": 20.0, "max_dose": 2500.0},
        ],
        "caution": "표준 농도 ≤5 mg/mL (수액제한 시 중심정맥 ≤10 mg/mL). ≤10~15 mg/min 투여(Red man syndrome). TDM(AUC/MIC) 추적.",
    },
    {
        "id": "pip_tazo", "name": "피페라실린-타조박탐", "eng": "Piperacillin-Tazobactam", "brand": "타조신",
        "category": "항생제", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "renal_table", "uses_weight": False, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {
                "label": "표준 (원내폐렴/녹농균, 30분)",
                "rules": [
                    (40, "4.5 g", "q6h", "NS/D5W 100 mL", 30, "표준 용량"),
                    (20, "3.375 g", "q6h", "NS/D5W 100 mL", 30, "CrCl 20~40 감량"),
                    (0, "2.25 g", "q6h", "NS/D5W 50 mL", 30, "CrCl <20 감량"),
                ],
            },
            {
                "label": "일반 감염 (30분)",
                "rules": [
                    (40, "4.5 g", "q8h", "NS/D5W 100 mL", 30, "표준 용량"),
                    (20, "2.25 g", "q6h", "NS/D5W 50 mL", 30, "CrCl 20~40 감량"),
                    (0, "2.25 g", "q8h", "NS/D5W 50 mL", 30, "CrCl <20 감량"),
                ],
            },
            {
                "label": "연장주입 EI (중증/녹농균, 4시간)",
                "rules": [
                    (20, "4.5 g", "q8h (4시간 연장주입)", "NS/D5W 100 mL", 240, "연장주입 프로토콜"),
                    (0, "4.5 g", "q12h (4시간 연장주입)", "NS/D5W 100 mL", 240, "CrCl <20 연장주입 감량"),
                ],
            },
        ],
        "caution": "아미노글리코사이드와 동일 라인 혼합 금지(불활성화). 신기능 저하 시 감량 필수.",
    },
    {
        "id": "ceftriaxone", "name": "세프트리악손", "eng": "Ceftriaxone", "brand": "로세핀",
        "category": "항생제", "diluent": "NS 또는 5% DW (Ca 수액 금기)", "diluent_warn": True,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "일반 감염 (2g q24h)", "dose": "2 g", "interval": "q24h", "fluid": "NS/D5W 100 mL", "mins": 30},
            {"label": "경증 / 요로감염 (1g q24h)", "dose": "1 g", "interval": "q24h", "fluid": "NS/D5W 50 mL", "mins": 30},
            {"label": "세균성 수막염 (2g q12h)", "dose": "2 g", "interval": "q12h", "fluid": "NS/D5W 100 mL", "mins": 30},
        ],
        "caution": "H/S(하트만) 등 칼슘 함유 수액·TPN과 절대 배합금기(치명적 침전). 신기능 감량 불필요.",
    },
    {
        "id": "cefepime", "name": "세페핌", "eng": "Cefepime", "brand": "맥스핌",
        "category": "항생제", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "renal_table", "uses_weight": False, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {
                "label": "중증 / 열성호중구감소증 (2g 기준)",
                "rules": [
                    (60, "2 g", "q8h", "NS/D5W 100 mL", 30, "표준 고용량"),
                    (30, "2 g", "q12h", "NS/D5W 100 mL", 30, "CrCl 30~60 감량"),
                    (11, "2 g", "q24h", "NS/D5W 100 mL", 30, "CrCl 11~29 감량"),
                    (0, "1 g", "q24h", "NS/D5W 50 mL", 30, "CrCl ≤10 감량 (뇌병증 주의)"),
                ],
            },
            {
                "label": "일반 중등도 감염 (1~2g q12h 기준)",
                "rules": [
                    (60, "2 g", "q12h", "NS/D5W 100 mL", 30, "표준 용량"),
                    (30, "2 g", "q24h", "NS/D5W 100 mL", 30, "CrCl 30~60 감량"),
                    (11, "1 g", "q24h", "NS/D5W 50 mL", 30, "CrCl 11~29 감량"),
                    (0, "500 mg", "q24h", "NS/D5W 50 mL", 30, "CrCl ≤10 감량"),
                ],
            },
        ],
        "caution": "신기능 저하 시 미감량하면 Cefepime 유발 뇌병증(의식저하·근간대경련) 위험 매우 높음.",
    },
    {
        "id": "cefazolin", "name": "세파졸린", "eng": "Cefazolin", "brand": "세파졸린",
        "category": "항생제", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "renal_table", "uses_weight": False, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {
                "label": "MSSA 균혈증 / 일반 감염 (2g q8h)",
                "rules": [
                    (35, "2 g", "q8h", "NS/D5W 100 mL", 30, "표준 용량"),
                    (11, "1~2 g", "q12h", "NS/D5W 100 mL", 30, "CrCl 11~34 감량"),
                    (0, "1 g", "q24h", "NS/D5W 50 mL", 30, "CrCl ≤10 감량"),
                ],
            },
            {
                "label": "수술 예방적 항생제 (단회)",
                "rules": [(0, "2 g (≥120kg 시 3 g)", "절개 30~60분 전 단회", "NS/D5W 50~100 mL", 30, "수술 4시간 경과 시 재투여")],
            },
        ],
        "caution": "1g은 3~5분 천천히 IV push도 가능. MSSA 중증 감염 시 2g q8h 권장.",
    },
    {
        "id": "meropenem", "name": "메로페넴", "eng": "Meropenem", "brand": "메로펜",
        "category": "항생제", "diluent": "NS 권장 (D5W 안정성 짧음)", "diluent_warn": True,
        "calc_type": "renal_table", "uses_weight": False, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {
                "label": "표준 중증 감염 (1g q8h 기준)",
                "rules": [
                    (51, "1 g", "q8h", "NS 100 mL", 30, "표준 용량"),
                    (26, "1 g", "q12h", "NS 100 mL", 30, "CrCl 26~50 감량"),
                    (10, "500 mg", "q12h", "NS 50 mL", 30, "CrCl 10~25 감량"),
                    (0, "500 mg", "q24h", "NS 50 mL", 30, "CrCl <10 감량"),
                ],
            },
            {
                "label": "연장주입 EI (3시간 정주)",
                "rules": [
                    (51, "1 g", "q8h (3시간 연장주입)", "NS 100 mL", 180, "NS 실온 4시간 안정"),
                    (26, "1 g", "q12h (3시간 연장주입)", "NS 100 mL", 180, "CrCl 26~50 감량"),
                    (0, "500 mg", "q12~24h (3시간 연장주입)", "NS 50 mL", 180, "CrCl ≤25 감량"),
                ],
            },
            {
                "label": "세균성 수막염 (2g q8h 기준)",
                "rules": [
                    (51, "2 g", "q8h", "NS 100 mL", 30, "수막염 고용량"),
                    (26, "2 g", "q12h", "NS 100 mL", 30, "CrCl 26~50 감량"),
                    (0, "1 g", "q12~24h", "NS 100 mL", 30, "CrCl ≤25 감량"),
                ],
            },
        ],
        "caution": "Valproate와 병용 절대 금기(발프로산 농도 급감 → 발작). 연장주입 시 반드시 NS 사용.",
    },
    {
        "id": "ertapenem", "name": "에르타페넴", "eng": "Ertapenem", "brand": "인반즈",
        "category": "항생제", "diluent": "NS 전용 (포도당 수액 불가)", "diluent_warn": True,
        "calc_type": "renal_table", "uses_weight": False, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {
                "label": "ESBL / 복강내·요로감염 (q24h)",
                "rules": [
                    (31, "1 g", "q24h", "NS 50 mL", 30, "표준 용량"),
                    (0, "500 mg", "q24h", "NS 50 mL", 30, "CrCl ≤30 감량"),
                ],
            },
        ],
        "caution": "5% DW 등 포도당 함유 수액 사용 절대 금지! 조제 후 6시간 이내 투여. 녹농균 커버 불가.",
    },
    {
        "id": "levofloxacin", "name": "레보플록사신", "eng": "Levofloxacin", "brand": "크라비트",
        "category": "항생제", "diluent": "프리믹스 (NS / 5% DW)", "diluent_warn": False,
        "calc_type": "renal_table", "uses_weight": False, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {
                "label": "폐렴 / 녹농균 (750mg 기준)",
                "rules": [
                    (50, "750 mg", "q24h", "프리믹스 150 mL", 90, "표준 고용량"),
                    (20, "750 mg", "q48h", "프리믹스 150 mL", 90, "CrCl 20~49 감량"),
                    (0, "750 mg 첫회 → 500 mg", "q48h", "프리믹스 100 mL", 60, "CrCl <20 감량"),
                ],
            },
            {
                "label": "일반 감염 (500mg 기준)",
                "rules": [
                    (50, "500 mg", "q24h", "프리믹스 100 mL", 60, "표준 용량"),
                    (20, "500 mg 첫회 → 250 mg", "q24h", "프리믹스 50~100 mL", 60, "CrCl 20~49 감량"),
                    (0, "500 mg 첫회 → 250 mg", "q48h", "프리믹스 50~100 mL", 60, "CrCl <20 감량"),
                ],
            },
        ],
        "caution": "500mg은 ≥60분, 750mg은 ≥90분 정주 필수(급속주입 시 저혈압 · QT 연장).",
    },
    {
        "id": "azithromycin", "name": "아지스로마이신", "eng": "Azithromycin", "brand": "지스로맥스",
        "category": "항생제", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "표준 농도 2 mg/mL (1시간)", "dose": "500 mg", "interval": "q24h", "fluid": "NS/D5W 250 mL", "mins": 60},
            {"label": "저농도 1 mg/mL (정맥염 민감 시, 3시간)", "dose": "500 mg", "interval": "q24h", "fluid": "NS/D5W 500 mL", "mins": 180},
        ],
        "caution": "2 mg/mL 초과 농도 및 IV Bolus 절대 금지(심한 국소 정맥염 · QT 연장).",
    },
    {
        "id": "metronidazole", "name": "메트로니다졸", "eng": "Metronidazole", "brand": "후라질",
        "category": "항생제", "diluent": "프리믹스 (추가 희석 불필요)", "diluent_warn": False,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "표준 혐기성 / CDI (500mg q8h)", "dose": "500 mg", "interval": "q8h", "fluid": "프리믹스 100 mL", "mins": 45},
        ],
        "caution": "냉장 보관 금지(침전). 중증 간부전 시 50% 감량 고려. 음주 금기.",
    },
    {
        "id": "amp_sulbactam", "name": "암피실린-설박탐", "eng": "Ampicillin-Sulbactam", "brand": "유나신",
        "category": "항생제", "diluent": "NS 권장 (D5W 안정성 낮음)", "diluent_warn": True,
        "calc_type": "renal_table", "uses_weight": False, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {
                "label": "표준 (3g q6h 기준)",
                "rules": [
                    (30, "3 g", "q6h", "NS 100 mL", 30, "표준 용량"),
                    (15, "3 g", "q12h", "NS 100 mL", 30, "CrCl 15~29 감량"),
                    (0, "3 g", "q24h", "NS 100 mL", 30, "CrCl <15 감량"),
                ],
            },
            {
                "label": "CRAB 고용량 (3g q4h / 4시간 연장)",
                "rules": [
                    (30, "3 g", "q4h (또는 4시간 연장주입)", "NS 100 mL", 240, "CRAB 고용량 프로토콜"),
                    (0, "3 g", "q6~8h", "NS 100 mL", 60, "신기능 저하 시 조정"),
                ],
            },
        ],
        "caution": "NS에서는 실온 8시간 안정, D5W에서는 2시간 내 투여 필요.",
    },
    {
        "id": "ampicillin", "name": "암피실린", "eng": "Ampicillin", "brand": "암피실린",
        "category": "항생제", "diluent": "NS 전용 권장 (D5W 불안정)", "diluent_warn": True,
        "calc_type": "renal_table", "uses_weight": False, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {
                "label": "리스테리아 수막염 / 심내막염 (2g q4h)",
                "rules": [
                    (50, "2 g", "q4h", "NS 100 mL", 30, "표준 고용량"),
                    (10, "2 g", "q6~8h", "NS 100 mL", 30, "CrCl 10~49 감량"),
                    (0, "2 g", "q12h", "NS 100 mL", 30, "CrCl <10 감량"),
                ],
            },
            {
                "label": "일반 장구균 감염 (2g q6h)",
                "rules": [
                    (50, "2 g", "q6h", "NS 100 mL", 30, "표준 용량"),
                    (10, "2 g", "q8~12h", "NS 100 mL", 30, "CrCl 10~49 감량"),
                    (0, "2 g", "q12~24h", "NS 100 mL", 30, "CrCl <10 감량"),
                ],
            },
        ],
        "caution": "D5W에서 빠르게 불활성화됨. 조제 후 1~2시간 내 투여. 급속주입 시 발작 위험.",
    },
    {
        "id": "penicillin_g", "name": "페니실린 G", "eng": "Penicillin G Potassium", "brand": "페니실린 G",
        "category": "항생제", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "renal_table", "uses_weight": False, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {
                "label": "신경매독 / 심내막염 (400만 U q4h)",
                "rules": [
                    (50, "400만 U", "q4h", "NS/D5W 100 mL", 45, "표준 고용량"),
                    (10, "300만 U", "q4~6h", "NS/D5W 100 mL", 45, "CrCl 10~49 감량"),
                    (0, "200만 U", "q6h", "NS/D5W 100 mL", 45, "CrCl <10 감량"),
                ],
            },
        ],
        "caution": "100만 U당 칼륨(K⁺) 약 1.7 mEq 함유 → 고용량·신부전 시 고칼륨혈증 및 발작 주의.",
    },
    {
        "id": "nafcillin", "name": "나프실린", "eng": "Nafcillin", "brand": "나프실린",
        "category": "항생제", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "MSSA 균혈증 / 심내막염 (2g q4h)", "dose": "2 g", "interval": "q4h", "fluid": "NS/D5W 100 mL", "mins": 45},
            {"label": "일반 연조직 감염 (1~2g q6h)", "dose": "1~2 g", "interval": "q6h", "fluid": "NS/D5W 50~100 mL", "mins": 30},
        ],
        "caution": "혈관 외 유출 시 조직괴사 및 심한 정맥염 위험(장기 투여 시 중심정맥관 권장). 신기능 감량 불필요.",
    },
    {
        "id": "colistin", "name": "콜리스틴", "eng": "Colistimethate Sodium (Colistin)", "brand": "콜리스틴",
        "category": "항생제", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "renal_table", "uses_weight": False, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {
                "label": "유지 용량 (CBA 기준, Loading 300mg 후)",
                "rules": [
                    (80, "180 mg CBA (540만 IU)", "q12h", "NS/D5W 100 mL", 45, "CrCl ≥80 유지"),
                    (50, "150 mg CBA (450만 IU)", "q12h", "NS/D5W 100 mL", 45, "CrCl 50~79 유지"),
                    (30, "110~125 mg CBA (350만 IU)", "q12h", "NS/D5W 100 mL", 45, "CrCl 30~49 감량"),
                    (10, "75~100 mg CBA (250만 IU)", "q12h", "NS/D5W 50 mL", 45, "CrCl 10~29 감량"),
                    (0, "65 mg CBA (200만 IU)", "q12h (HD 후 보충)", "NS/D5W 50 mL", 45, "CrCl <10 감량"),
                ],
            },
            {
                "label": "초기 Loading (신기능 무관 1회)",
                "rules": [(0, "300 mg CBA (900만 IU)", "초회 1회 Loading", "NS/D5W 100 mL", 60, "12시간 후 유지 시작")],
            },
        ],
        "caution": "CBA mg과 IU 단위 혼동 절대 주의 (150mg CBA ≈ 450만 IU). 신독성·신경독성 추적 필수.",
    },
    {
        "id": "teicoplanin", "name": "테이코플라닌", "eng": "Teicoplanin", "brand": "타고시드",
        "category": "항생제", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "weight_simple", "uses_weight": True, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {"label": "일반 MRSA (6 mg/kg)", "mg_kg": 6.0, "unit": "mg", "fluid": "NS/D5W 100 mL", "mins": 30, "interval": "Loading q12h×3회 → 유지 q24h", "renal_note": "4일째부터 CrCl 30~80은 q48h, <30은 q72h"},
            {"label": "중증 / 골관절·심내막염 (12 mg/kg)", "mg_kg": 12.0, "unit": "mg", "fluid": "NS/D5W 100 mL", "mins": 30, "interval": "Loading q12h×3~5회 → 유지 q24h", "renal_note": "4일째부터 CrCl 30~80은 q48h, <30은 q72h"},
        ],
        "caution": "용해 시 거품이 심하므로 세게 흔들지 말고 부드럽게 굴려서 용해(거품 시 15분 방치).",
    },
    # ======================== 항바이러스·항진균 (8종) ========================
    {
        "id": "acyclovir", "name": "아시클로버", "eng": "Acyclovir", "brand": "조비락스",
        "category": "항바이러스·진균", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "acyclovir", "uses_weight": True, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {"label": "대상포진(VZV) / HSV 뇌염 (10 mg/kg)", "mg_kg": 10.0},
            {"label": "단순포진(HSV) 점막피부 (5 mg/kg)", "mg_kg": 5.0},
        ],
        "caution": "최종 농도 ≤7 mg/mL 필수 · ≥60분 정주 · 냉장금지. 비만 시 이상체중(IBW) 적용. 결정뇨 예방 수액공급.",
    },
    {
        "id": "ganciclovir", "name": "간시클로버", "eng": "Ganciclovir", "brand": "싸이메빈",
        "category": "항바이러스·진균", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "ganciclovir", "uses_weight": True, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {"label": "CMV 유도요법 (5 mg/kg q12h 기준)", "mode": "induction"},
            {"label": "CMV 유지요법 (5 mg/kg q24h 기준)", "mode": "maintenance"},
        ],
        "caution": "최종 농도 ≤10 mg/mL · ≥60분 정주. 세포독성 약물 취급 주의. 호중구·혈소판 감소 추적.",
    },
    {
        "id": "remdesivir", "name": "렘데시비르", "eng": "Remdesivir", "brand": "베클루리",
        "category": "항바이러스·진균", "diluent": "NS 전용", "diluent_warn": True,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "Day 1 Loading (200 mg)", "dose": "200 mg", "interval": "Day 1 단회", "fluid": "NS 250 mL", "mins": 60},
            {"label": "Day 2~ 유지 (100 mg q24h)", "dose": "100 mg", "interval": "q24h", "fluid": "NS 100 mL", "mins": 45},
        ],
        "caution": "NS 전용(타 수액 금지). 30~120분 정주. 서맥·과민반응 및 간수치(AST/ALT) 추적.",
    },
    {
        "id": "peramivir", "name": "페라미비르", "eng": "Peramivir", "brand": "페라미플루",
        "category": "항바이러스·진균", "diluent": "NS 또는 5% DW (프리믹스)", "diluent_warn": False,
        "calc_type": "renal_table", "uses_weight": False, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {
                "label": "성인 인플루엔자 표준 (300mg 단회)",
                "rules": [
                    (50, "300 mg", "단회 투여", "프리믹스 100 mL", 20, "표준 용량 (≥15분)"),
                    (30, "100 mg", "단회 투여", "NS 100 mL", 20, "CrCl 30~49 감량"),
                    (10, "50 mg", "단회 투여", "NS 100 mL", 20, "CrCl 10~29 감량"),
                    (0, "50 mg (투석 후)", "단회 투여", "NS 100 mL", 20, "CrCl <10 감량"),
                ],
            },
            {
                "label": "중증 / 합병증 고위험 (600mg 단회)",
                "rules": [
                    (50, "600 mg", "단회 투여", "프리믹스 200 mL (100mL×2)", 30, "중증 고용량"),
                    (30, "200 mg", "단회 투여", "NS 100 mL", 20, "CrCl 30~49 감량"),
                    (0, "100 mg", "단회 투여", "NS 100 mL", 20, "CrCl <30 감량"),
                ],
            },
        ],
        "caution": "증상 발현 48시간 이내 투여 권장. 최소 15분 이상 점적정주.",
    },
    {
        "id": "fluconazole", "name": "플루코나졸", "eng": "Fluconazole", "brand": "디푸루칸",
        "category": "항바이러스·진균", "diluent": "프리믹스 (추가 희석 불필요)", "diluent_warn": False,
        "calc_type": "renal_table", "uses_weight": False, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {
                "label": "칸디다혈증 유지 (400mg q24h 기준)",
                "rules": [
                    (51, "400 mg", "q24h (첫날 800mg Loading)", "프리믹스 200 mL", 120, "≤200 mg/hr"),
                    (0, "200 mg", "q24h (첫날 800mg Loading 후 50% 감량)", "프리믹스 100 mL", 60, "CrCl ≤50 감량"),
                ],
            },
            {
                "label": "식도/요로 칸디다 (200mg q24h 기준)",
                "rules": [
                    (51, "200 mg", "q24h", "프리믹스 100 mL", 60, "≤200 mg/hr"),
                    (0, "100 mg", "q24h", "프리믹스 50 mL", 60, "CrCl ≤50 감량"),
                ],
            },
        ],
        "caution": "최대 주입속도 200 mg/hr 준수. QT 연장 및 CYP 상호작용(와파린·타크로리무스) 확인.",
    },
    {
        "id": "ambisome", "name": "리포솜 암포테리신 B", "eng": "Liposomal Amphotericin B", "brand": "암비솜",
        "category": "항바이러스·진균", "diluent": "5% DW 전용 (NS 절대 금지!)", "diluent_warn": True,
        "calc_type": "weight_simple", "uses_weight": True, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "표준 침습성 진균 (3 mg/kg/day)", "mg_kg": 3.0, "unit": "mg", "fluid": "5% DW 250 mL (0.2~2 mg/mL)", "mins": 120, "interval": "q24h"},
            {"label": "중증 / 털곰팡이·뇌수막염 (5 mg/kg/day)", "mg_kg": 5.0, "unit": "mg", "fluid": "5% DW 250~500 mL (0.2~2 mg/mL)", "mins": 120, "interval": "q24h"},
        ],
        "caution": "NS 접촉 시 즉시 침전! 투여 전후 반드시 5% DW 플러싱. 5μm 필터 사용. K⁺·Mg²⁺·Cr 추적.",
    },
    {
        "id": "micafungin", "name": "미카펀진", "eng": "Micafungin", "brand": "마이카민",
        "category": "항바이러스·진균", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "칸디다혈증 (100mg q24h)", "dose": "100 mg", "interval": "q24h", "fluid": "NS/D5W 100 mL", "mins": 60},
            {"label": "식도 칸디다증 (150mg q24h)", "dose": "150 mg", "interval": "q24h", "fluid": "NS/D5W 100 mL", "mins": 60},
            {"label": "예방적 투여 (50mg q24h)", "dose": "50 mg", "interval": "q24h", "fluid": "NS/D5W 100 mL", "mins": 60},
        ],
        "caution": "투여 전 라인 NS 플러싱. 차광 유지. 신기능·경중등도 간기능 감량 불필요.",
    },
    {
        "id": "caspofungin", "name": "카스포펀진", "eng": "Caspofungin", "brand": "칸시다스",
        "category": "항바이러스·진균", "diluent": "NS 또는 H/S (포도당 수액 금지!)", "diluent_warn": True,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "Day 1 Loading (70 mg)", "dose": "70 mg", "interval": "Day 1 단회", "fluid": "NS 250 mL", "mins": 60},
            {"label": "유지 용량 (50 mg q24h)", "dose": "50 mg", "interval": "q24h", "fluid": "NS 250 mL (수액제한 100 mL)", "mins": 60},
            {"label": "중등도 간부전 Child B (35 mg q24h)", "dose": "35 mg", "interval": "q24h", "fluid": "NS 100~250 mL", "mins": 60},
        ],
        "caution": "5% DW 등 포도당 함유 수액 절대 사용 금지(불안정). IV Bolus 금지.",
    },
    # ======================== 철분·전해질·영양 (10종) ========================
    {
        "id": "ferinject", "name": "페릭 카르복시말토스", "eng": "Ferric Carboxymaltose", "brand": "페린젝트",
        "category": "철분·전해질·영양", "diluent": "NS 전용", "diluent_warn": True,
        "calc_type": "ferinject", "uses_weight": True, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "Hb < 10 g/dL (중증 빈혈)", "hb_low": True},
            {"label": "Hb ≥ 10 g/dL (경~중등도 빈혈)", "hb_low": False},
        ],
        "caution": "NS 전용(최종농도 ≥2 mg/mL, 250mL 초과 금지). 1회 최대 min(20mg/kg, 1000mg), 주 1회. 저인산혈증 주의.",
    },
    {
        "id": "venoferrum", "name": "철 수크로스", "eng": "Iron Sucrose", "brand": "베노훼럼",
        "category": "철분·전해질·영양", "diluent": "NS 전용", "diluent_warn": True,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "100 mg (1 Amp, 주 1~3회)", "dose": "100 mg (1 Amp)", "interval": "주 1~3회", "fluid": "NS 100 mL", "mins": 20},
            {"label": "200 mg (2 Amp, 주 1~2회)", "dose": "200 mg (2 Amp)", "interval": "주 1~2회", "fluid": "NS 200 mL", "mins": 30},
        ],
        "caution": "NS 전용. 1회 최대 200mg 권장. 혈관 외 유출 시 피부 갈색 착색 주의.",
    },
    {
        "id": "kcl", "name": "염화칼륨 (KCl)", "eng": "Potassium Chloride", "brand": "KCl",
        "category": "철분·전해질·영양", "diluent": "NS 권장 (D5W는 K⁺ 일시 하강 가능)", "diluent_warn": True,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "말초정맥 20 mEq (40 mEq/L, 5 mEq/hr)", "dose": "KCl 20 mEq", "interval": "4시간 정주", "fluid": "NS 500 mL", "mins": 240},
            {"label": "말초정맥 40 mEq (40 mEq/L, 10 mEq/hr)", "dose": "KCl 40 mEq", "interval": "4시간 정주", "fluid": "NS 1,000 mL", "mins": 240},
            {"label": "중심정맥 20 mEq (응급, 10~20 mEq/hr)", "dose": "KCl 20 mEq", "interval": "1~2시간 (ECG 감시)", "fluid": "NS 100 mL", "mins": 90},
        ],
        "caution": "원액 IV Push 절대 금지(심정지)! 말초 최대 농도 40 mEq/L · 최대 속도 10 mEq/hr 준수.",
    },
    {
        "id": "mgso4", "name": "황산마그네슘", "eng": "Magnesium Sulfate (MgSO₄)", "brand": "마그네신",
        "category": "철분·전해질·영양", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "경~중등도 저마그네슘 (2 g)", "dose": "MgSO₄ 2 g (10% 20mL)", "interval": "1~2시간 정주", "fluid": "NS/D5W 100 mL", "mins": 90},
            {"label": "중증 저마그네슘 ≤1.0 (4 g)", "dose": "MgSO₄ 4 g (10% 40mL)", "interval": "4시간 정주", "fluid": "NS/D5W 250 mL", "mins": 240},
            {"label": "Torsades de Pointes 응급 (2 g)", "dose": "MgSO₄ 2 g", "interval": "5~15분 응급 정주", "fluid": "NS/D5W 50 mL", "mins": 10},
        ],
        "caution": "CrCl <30 시 50% 감량 및 심부건반사(DTR)·혈중 Mg 추적. 급속주입 시 홍조·저혈압.",
    },
    {
        "id": "ca_gluconate", "name": "글루콘산칼슘 10%", "eng": "Calcium Gluconate 10%", "brand": "칼슘글루코네이트",
        "category": "철분·전해질·영양", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "저칼슘혈증 보충 (1~2 g)", "dose": "1~2 g (10% 10~20mL)", "interval": "10~20분 정주", "fluid": "NS/D5W 100 mL", "mins": 20},
            {"label": "고칼륨 심전도 변화 응급 (1 g)", "dose": "1 g (10% 10mL)", "interval": "2~5분 천천히 (ECG 감시)", "fluid": "원액 또는 NS 50 mL", "mins": 5},
        ],
        "caution": "Ceftriaxone·중탄산나트륨·인산염과 혼합 절대 금지(침전). 디곡신 복용 시 서맥·부정맥 주의.",
    },
    {
        "id": "k_phos", "name": "인산칼륨 (K-Phos)", "eng": "Potassium Phosphate", "brand": "포타슘포스페이트",
        "category": "철분·전해질·영양", "diluent": "NS 또는 5% DW (Ca 수액 금기)", "diluent_warn": True,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "경~중등도 (15 mmol, K⁺ 22mEq 함유)", "dose": "15 mmol (K⁺ 22 mEq)", "interval": "4시간 정주", "fluid": "NS/D5W 250 mL", "mins": 240},
            {"label": "중증 저인산혈증 (30 mmol, K⁺ 44mEq 함유)", "dose": "30 mmol (K⁺ 44 mEq)", "interval": "6시간 정주", "fluid": "NS/D5W 500 mL", "mins": 360},
        ],
        "caution": "혈청 K⁺ <4.0일 때 선택 (≥4.0이면 Na-Phos!). H/S 등 칼슘 수액과 혼합 절대 금지. ≤7.5 mmol/hr.",
    },
    {
        "id": "na_phos", "name": "인산나트륨 (Na-Phos)", "eng": "Sodium Phosphate", "brand": "소듐포스페이트",
        "category": "철분·전해질·영양", "diluent": "NS 또는 5% DW (Ca 수액 금기)", "diluent_warn": True,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "경~중등도 (15 mmol, Na⁺ 20mEq 함유)", "dose": "15 mmol (Na⁺ 20 mEq)", "interval": "4시간 정주", "fluid": "NS/D5W 250 mL", "mins": 240},
            {"label": "중증 저인산혈증 (30 mmol, Na⁺ 40mEq 함유)", "dose": "30 mmol (Na⁺ 40 mEq)", "interval": "6시간 정주", "fluid": "NS/D5W 500 mL", "mins": 360},
        ],
        "caution": "혈청 K⁺ ≥4.0인 저인산혈증 시 선택. 칼슘 수액 혼합 금지. 급속주입 시 저칼슘혈증·테타니.",
    },
    {
        "id": "thiamine", "name": "티아민 (비타민 B1)", "eng": "Thiamine", "brand": "티아민 / 비타민 B1",
        "category": "철분·전해질·영양", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "베르니케 뇌병증 (500mg q8h × 3일)", "dose": "500 mg", "interval": "q8h (3일 후 250mg q24h)", "fluid": "NS/D5W 100 mL", "mins": 30},
            {"label": "일반 보충 / 예방 (100mg q24h)", "dose": "100 mg", "interval": "q24h", "fluid": "NS/D5W 100 mL", "mins": 30},
        ],
        "caution": "베르니케 의심 시 포도당 수액 투여 전 또는 동시에 투여 필수.",
    },
    {
        "id": "albumin_20", "name": "알부민 20%", "eng": "Albumin 20%", "brand": "알부민 20%",
        "category": "철분·전해질·영양", "diluent": "원액 그대로 (희석 불필요)", "diluent_warn": False,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "일반 투여 (100 mL, 1~2시간)", "dose": "20% 100 mL (20 g)", "interval": "1~2시간 정주", "fluid": "원액 100 mL", "mins": 90},
            {"label": "폐부종·심부전 고위험 (100 mL, 3~4시간)", "dose": "20% 100 mL (20 g)", "interval": "3~4시간 저속 정주", "fluid": "원액 100 mL", "mins": 210},
        ],
        "caution": "멸균주사용수 희석 절대 금지(용혈). 대량 복수천자 시 복수 1L당 6~8g 보충.",
    },
    {
        "id": "ivig", "name": "면역글로불린 (IVIG)", "eng": "Intravenous Immunoglobulin", "brand": "리브감마 / 아이비글로불린",
        "category": "철분·전해질·영양", "diluent": "원액 (전용 라인 단독 투여)", "diluent_warn": True,
        "calc_type": "ivig", "uses_weight": True, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "5일 분할 (0.4 g/kg/day × 5일)", "g_kg": 0.4, "days": 5},
            {"label": "2일 분할 (1.0 g/kg/day × 2일)", "g_kg": 1.0, "days": 2},
        ],
        "caution": "단독 라인 투여. 첫 30분 0.5 mL/kg/hr 시작 → 30분마다 증량(최대 3~5 mL/kg/hr). 신손상·혈전 주의.",
    },
    # ======================== 신경·진통·기타 (9종) ========================
    {
        "id": "valproate", "name": "발프로산 IV", "eng": "Valproate Sodium", "brand": "데파킨주",
        "category": "신경·진통·기타", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "weight_simple", "uses_weight": True, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "뇌전증지속증 Loading (40 mg/kg, 최대 3g)", "mg_kg": 40.0, "max_dose": 3000.0, "unit": "mg", "fluid": "NS/D5W 100 mL", "mins": 15, "interval": "단회 Loading (≤6 mg/kg/min)"},
            {"label": "일반 Loading (20 mg/kg)", "mg_kg": 20.0, "max_dose": 2000.0, "unit": "mg", "fluid": "NS/D5W 100 mL", "mins": 15, "interval": "단회 Loading"},
        ],
        "caution": "Carbapenem계(메로페넴 등)와 병용 절대 금기! 고암모니아혈증·간독성·혈소판감소 주의.",
    },
    {
        "id": "phenytoin", "name": "페니토인", "eng": "Phenytoin", "brand": "페니토인주",
        "category": "신경·진통·기타", "diluent": "NS 전용 (5% DW 절대 금지!)", "diluent_warn": True,
        "calc_type": "phenytoin", "uses_weight": True, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "성인 Loading (20 mg/kg, ≤50 mg/min)", "mg_kg": 20.0, "max_rate": 50.0},
            {"label": "고령/심질환 Loading (15 mg/kg, ≤25 mg/min)", "mg_kg": 15.0, "max_rate": 25.0},
        ],
        "caution": "5% DW 접촉 시 즉시 결정 침전! 투여 전후 NS 플러싱 + 0.22μm 필터 필수. ECG/BP 감시. Purple glove 주의.",
    },
    {
        "id": "fosphenytoin", "name": "포스페니토인", "eng": "Fosphenytoin", "brand": "세레빅스",
        "category": "신경·진통·기타", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "weight_simple", "uses_weight": True, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "Status epilepticus Loading (20 mg PE/kg)", "mg_kg": 20.0, "max_dose": 1500.0, "unit": "mg PE", "fluid": "NS/D5W 100 mL", "mins": 15, "interval": "단회 Loading (≤150 mg PE/min)"},
        ],
        "caution": "반드시 PE(Phenytoin Equivalents) 단위로 처방! ECG/BP 모니터링. 회음부 소양감 발생 시 속도 감속.",
    },
    {
        "id": "levetiracetam", "name": "레비티라세탐", "eng": "Levetiracetam", "brand": "케프라주",
        "category": "신경·진통·기타", "diluent": "NS 또는 5% DW 또는 H/S", "diluent_warn": False,
        "calc_type": "weight_simple", "uses_weight": True, "uses_crcl": True, "has_restrict": False,
        "scenarios": [
            {"label": "Status epilepticus Loading (60 mg/kg, 최대 4.5g)", "mg_kg": 60.0, "max_dose": 4500.0, "unit": "mg", "fluid": "NS/D5W 100 mL", "mins": 15, "interval": "단회 Loading"},
            {"label": "표준 유지 (500~1000 mg q12h)", "fixed_dose": "500~1,000 mg", "unit": "mg", "fluid": "NS/D5W 100 mL", "mins": 15, "interval": "q12h", "renal_note": "CrCl 50~80: 500~1000 q12h / 30~50: 250~750 q12h / <30: 250~500 q12h"},
        ],
        "caution": "15분 정주. 신배설 약물로 유지요법 시 CrCl에 따른 감량 필요.",
    },
    {
        "id": "acetaminophen_iv", "name": "아세트아미노펜 IV", "eng": "Acetaminophen IV", "brand": "파세타 / 프로파세타몰",
        "category": "신경·진통·기타", "diluent": "프리믹스 1g/100mL (프로파세타몰은 NS/D5W 100mL)", "diluent_warn": False,
        "calc_type": "acetaminophen", "uses_weight": True, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "아세트아미노펜 IV (파세타 등)", "is_propa": False},
            {"label": "프로파세타몰 IV (데노간 등, 1g = AAP 500mg)", "is_propa": True},
        ],
        "caution": "15분 정주. ≥50kg은 1회 1g(최대 4g/day), <50kg은 15 mg/kg(최대 3g/day). 간부전 시 감량.",
    },
    {
        "id": "ketorolac", "name": "케토롤락", "eng": "Ketorolac", "brand": "타라신 / 케로민",
        "category": "신경·진통·기타", "diluent": "원액 IV push 또는 NS 50mL", "diluent_warn": False,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "성인 <65세 & ≥50kg (30 mg q6h)", "dose": "30 mg", "interval": "q6h (최대 120mg/day)", "fluid": "원액 ≥15초 또는 NS 50 mL", "mins": 15},
            {"label": "≥65세 또는 <50kg 또는 신저하 (15 mg q6h)", "dose": "15 mg", "interval": "q6h (최대 60mg/day)", "fluid": "원액 ≥15초 또는 NS 50 mL", "mins": 15},
        ],
        "caution": "총 투여기간 5일 이내 제한. 위장관 출혈·신손상·출혈 위험 환자 금기.",
    },
    {
        "id": "iv_ppi", "name": "정주 PPI (에소메프라졸/판토프라졸)", "eng": "Esomeprazole / Pantoprazole IV", "brand": "넥시움 / 판토록",
        "category": "신경·진통·기타", "diluent": "NS 권장 (또는 5% DW)", "diluent_warn": False,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "일반 궤양 / 금식 (40 mg q24h)", "dose": "40 mg", "interval": "q24h", "fluid": "NS 100 mL", "mins": 20},
            {"label": "상부위장관 출혈 Loading (80 mg)", "dose": "80 mg", "interval": "단회 30분 후 8 mg/hr 지속", "fluid": "NS 100 mL", "mins": 30},
            {"label": "상부위장관 출혈 지속주입 (8 mg/hr)", "dose": "80 mg (0.8 mg/mL)", "interval": "10 mL/hr 지속 (72시간)", "fluid": "NS 100 mL", "mins": 600},
        ],
        "caution": "판토프라졸은 NS 안정성이 우수. 전용 라인 또는 투여 전후 플러싱 권장.",
    },
    {
        "id": "mpd_pulse", "name": "메틸프레드니솔론 펄스", "eng": "Methylprednisolone Pulse", "brand": "솔루메드롤 고용량",
        "category": "신경·진통·기타", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "고용량 펄스 (1,000 mg q24h × 3~5일)", "dose": "1,000 mg", "interval": "q24h × 3~5일", "fluid": "NS/D5W 250 mL", "mins": 60},
            {"label": "중등도 펄스 (500 mg q24h × 3~5일)", "dose": "500 mg", "interval": "q24h × 3~5일", "fluid": "NS/D5W 100 mL", "mins": 45},
        ],
        "caution": "급속주입(10분 이내) 시 치명적 부정맥·서맥·심정지 보고 → 최소 30~60분 정주. 혈당·혈압 감시.",
    },
    {
        "id": "tranexamic", "name": "트라넥삼산", "eng": "Tranexamic Acid (TXA)", "brand": "도란사민",
        "category": "신경·진통·기타", "diluent": "NS 또는 5% DW", "diluent_warn": False,
        "calc_type": "fixed", "uses_weight": False, "uses_crcl": False, "has_restrict": False,
        "scenarios": [
            {"label": "외상/출혈 Loading (1 g, 10~15분)", "dose": "1 g (1,000 mg)", "interval": "단회 (≤100 mg/min)", "fluid": "NS/D5W 100 mL", "mins": 15},
            {"label": "외상/출혈 유지 (1 g, 8시간 지속)", "dose": "1 g (1,000 mg)", "interval": "8시간 지속주입", "fluid": "NS/D5W 500 mL", "mins": 480},
        ],
        "caution": "급속주입 시 저혈압. 혈전색전증 위험·지주막하출혈·활동성 혈뇨(요관폐색) 주의.",
    },
]


def _extract_ml(fluid_text):
    m = re.search(r"(\d[\d,]*)\s*mL", fluid_text)
    if not m:
        return None
    return float(m.group(1).replace(",", ""))


def compute_dilution_order(drug, sc_idx, weight_kg, crcl, fluid_restrict=False):
    """환자 체중(kg), 신기능(CrCl), 선택 적응증에 맞춰 실전 처방 오더와 주입 속도를 계산합니다."""
    scenarios = drug["scenarios"]
    sc = scenarios[min(max(0, sc_idx), len(scenarios) - 1)]
    ctype = drug["calc_type"]

    renal_badge = ("표준 용량", "ok")
    dose_str = ""
    interval_str = ""
    fluid_str = ""
    rate_str = ""
    detail_note = ""

    if ctype == "tmp_smx":
        daily_tmp = sc["mg_kg_day"] * weight_kg
        freq = sc["freq"]
        interval_str = sc["interval"]
        if crcl < 15:
            daily_tmp *= 0.5
            renal_badge = (f"CrCl {crcl:g} → 투여 비권장 / 50% 이하 감량 (신장내과 상의)", "danger")
        elif crcl <= 30:
            daily_tmp *= 0.5
            renal_badge = (f"CrCl {crcl:g} (15~30) → 50% 신기능 감량 적용", "warn")
        else:
            renal_badge = (f"CrCl {crcl:g} (>30) → 표준 용량", "ok")

        single_tmp = daily_tmp / freq
        amps = round((single_tmp / 80.0) * 2) / 2.0  # 0.5 Amp 단위 반올림
        amps = max(0.5, amps)
        actual_tmp = amps * 80.0
        ml_per_amp = 75 if fluid_restrict else 125
        req_vol = int(round(amps * ml_per_amp))
        # 실전 수액 백 추천
        bag_vol = 100 if req_vol <= 100 else 250 if req_vol <= 250 else 500 if req_vol <= 500 else 1000
        dose_str = f"TMP {actual_tmp:g} mg ({amps:g} Amp)"
        fluid_str = f"5% DW {req_vol} mL (권장 백: {bag_vol} mL)"
        ml_hr_90 = req_vol / 1.5
        ml_hr_60 = req_vol / 1.0
        rate_str = f"60~90분 ({ml_hr_90:.0f}~{ml_hr_60:.0f} mL/hr)"
        stab = "2시간 내 투여" if fluid_restrict else "6시간 안정"
        detail_note = f"1일 총 TMP {daily_tmp:.0f} mg/day · 1Amp(80/400mg, 5mL)당 {ml_per_amp}mL 기준 ({stab})"

    elif ctype == "vancomycin":
        raw_dose = min(sc["max_dose"], sc["mg_kg"] * weight_kg)
        dose_mg = max(500.0, round(raw_dose / 250.0) * 250.0)
        if crcl >= 50:
            interval_str = "q12h"
            renal_badge = (f"CrCl {crcl:g} (≥50) → 표준 간격 q12h", "ok")
        elif crcl >= 30:
            interval_str = "q24h"
            renal_badge = (f"CrCl {crcl:g} (30~49) → 간격 연장 q24h", "warn")
        elif crcl >= 15:
            interval_str = "q24~48h (TDM 필수)"
            renal_badge = (f"CrCl {crcl:g} (15~29) → q24~48h 감량", "warn")
        else:
            interval_str = "초회 Loading 후 TDM 따라 재투여"
            renal_badge = (f"CrCl {crcl:g} (<15) → TDM 기반 재투여", "danger")

        max_conc = 10.0 if fluid_restrict else 5.0
        min_vol = dose_mg / max_conc
        bag_vol = 100 if min_vol <= 100 else 250 if min_vol <= 250 else 500
        mins = max(60, int(round(dose_mg / 15.0 / 15.0) * 15))
        if dose_mg > 1000 and mins < 90:
            mins = 90
        if dose_mg >= 1500 and mins < 120:
            mins = 120
        ml_hr = bag_vol / (mins / 60.0)
        dose_str = f"{dose_mg:g} mg"
        fluid_str = f"NS/D5W {bag_vol} mL ({dose_mg/bag_vol:.1f} mg/mL)"
        rate_str = f"{mins}분 ({ml_hr:.0f} mL/hr)"
        detail_note = f"체중 {weight_kg:g}kg × {sc['mg_kg']:g} mg/kg → 250mg 단위 반올림 · 농도 상한 ≤{max_conc:g} mg/mL"

    elif ctype == "acyclovir":
        raw_dose = sc["mg_kg"] * weight_kg
        dose_mg = max(100.0, round(raw_dose / 50.0) * 50.0)
        if crcl >= 50:
            interval_str = "q8h"
            renal_badge = (f"CrCl {crcl:g} (≥50) → 표준 q8h", "ok")
        elif crcl >= 25:
            interval_str = "q12h"
            renal_badge = (f"CrCl {crcl:g} (25~49) → 간격 연장 q12h", "warn")
        elif crcl >= 10:
            interval_str = "q24h"
            renal_badge = (f"CrCl {crcl:g} (10~24) → 간격 연장 q24h", "warn")
        else:
            dose_mg = max(100.0, round((dose_mg * 0.5) / 50.0) * 50.0)
            interval_str = "q24h (50% 감량)"
            renal_badge = (f"CrCl {crcl:g} (<10) → 50% 감량 + q24h", "danger")

        min_vol = dose_mg / 7.0
        bag_vol = 100 if min_vol <= 100 else 250 if min_vol <= 250 else 500
        dose_str = f"{dose_mg:g} mg"
        fluid_str = f"NS/D5W {bag_vol} mL ({dose_mg/bag_vol:.1f} mg/mL)"
        rate_str = f"60분 이상 ({bag_vol:.0f} mL/hr)"
        detail_note = f"체중 {weight_kg:g}kg × {sc['mg_kg']:g} mg/kg · 최대 농도 ≤7 mg/mL 기준 수액 자동 선택"

    elif ctype == "ganciclovir":
        is_ind = sc["mode"] == "induction"
        if crcl >= 70:
            mg_kg, interval_str = (5.0, "q12h") if is_ind else (5.0, "q24h")
            renal_badge = (f"CrCl {crcl:g} (≥70) → 표준 용량", "ok")
        elif crcl >= 50:
            mg_kg, interval_str = (2.5, "q12h") if is_ind else (2.5, "q24h")
            renal_badge = (f"CrCl {crcl:g} (50~69) → 50% 감량", "warn")
        elif crcl >= 25:
            mg_kg, interval_str = (2.5, "q24h") if is_ind else (1.25, "q24h")
            renal_badge = (f"CrCl {crcl:g} (25~49) → 감량 적용", "warn")
        elif crcl >= 10:
            mg_kg, interval_str = (1.25, "q24h") if is_ind else (0.625, "q24h")
            renal_badge = (f"CrCl {crcl:g} (10~24) → 감량 적용", "warn")
        else:
            mg_kg, interval_str = (1.25, "주 3회 (투석 후)") if is_ind else (0.625, "주 3회 (투석 후)")
            renal_badge = (f"CrCl {crcl:g} (<10) → 투석 후 주 3회", "danger")

        dose_mg = round((mg_kg * weight_kg) / 10.0) * 10.0
        bag_vol = 100 if dose_mg <= 1000 else 250
        dose_str = f"{dose_mg:g} mg ({mg_kg:g} mg/kg)"
        fluid_str = f"NS/D5W {bag_vol} mL ({dose_mg/bag_vol:.1f} mg/mL)"
        rate_str = f"60분 이상 ({bag_vol:.0f} mL/hr)"
        detail_note = f"체중 {weight_kg:g}kg 기준 · 최종 농도 ≤10 mg/mL 준수"

    elif ctype == "ferinject":
        # 국내 허가 페린젝트 총 철 필요량 표 (체중 & Hb 기준)
        if weight_kg < 35:
            total_need = 500
        elif weight_kg < 70:
            total_need = 1500 if sc["hb_low"] else 1000
        else:
            total_need = 2000 if sc["hb_low"] else 1500
        max_single = min(1000, int(round((20.0 * weight_kg) / 100.0) * 100))
        single_dose = min(total_need, max_single)
        if single_dose <= 500:
            fluid_str, mins = "NS 100 mL", 10
            rate_str = "≥ 6~15분 (400~600 mL/hr)"
        else:
            fluid_str, mins = "NS 250 mL", 15
            rate_str = "≥ 15분 (≤ 1,000 mL/hr)"
        remain = max(0, total_need - single_dose)
        dose_str = f"1회 {single_dose} mg (총 필요 {total_need} mg)"
        interval_str = f"잔여 {remain}mg은 ≥7일 후 투여" if remain > 0 else "단회 완료"
        renal_badge = (f"체중 {weight_kg:g}kg · 1회 상한 {max_single}mg 적용", "ok")
        detail_note = f"최종 농도 {single_dose / (100 if single_dose<=500 else 250):.1f} mg/mL (≥2 mg/mL 필수)"

    elif ctype == "ivig":
        day_g = round(sc["g_kg"] * weight_kg, 1)
        total_g = round(day_g * sc["days"], 1)
        start_ml_hr = round(0.5 * weight_kg, 1)
        max_ml_hr = round(3.0 * weight_kg, 1)
        dose_str = f"{day_g:g} g/day (총 {total_g:g} g)"
        interval_str = f"q24h × {sc['days']}일"
        fluid_str = "원액 그대로 (단독 라인)"
        rate_str = f"시작 {start_ml_hr:g} → 최대 {max_ml_hr:g} mL/hr"
        renal_badge = (f"체중 {weight_kg:g}kg 기준 속도 자동 산출", "ok")
        detail_note = "0.5 mL/kg/hr로 30분 투여 후 이상 없으면 30분마다 단계적 증량"

    elif ctype == "phenytoin":
        dose_mg = min(1500.0, round((sc["mg_kg"] * weight_kg) / 50.0) * 50.0)
        min_mins = max(20, int(round(dose_mg / sc["max_rate"])))
        bag_vol = 100 if dose_mg <= 1000 else 250
        ml_hr = bag_vol / (min_mins / 60.0)
        dose_str = f"{dose_mg:g} mg"
        interval_str = "단회 Loading"
        fluid_str = f"NS {bag_vol} mL ({dose_mg/bag_vol:.1f} mg/mL)"
        rate_str = f"≥ {min_mins}분 (≤ {ml_hr:.0f} mL/hr)"
        renal_badge = (f"최대 속도 ≤{sc['max_rate']:g} mg/min 기준 최소 시간 산출", "warn")
        detail_note = f"체중 {weight_kg:g}kg × {sc['mg_kg']:g} mg/kg · 5% DW 절대 금지, 0.22μm 필터 필수"

    elif ctype == "acetaminophen":
        if sc["is_propa"]:
            if weight_kg >= 50:
                dose_str, interval_str = "프로파세타몰 2 g (AAP 1 g)", "q6h (최대 8g/day)"
            else:
                mg = round((30.0 * weight_kg) / 100.0) * 100
                dose_str, interval_str = f"프로파세타몰 {mg:g} mg (AAP {mg/2:g} mg)", "q6h"
            fluid_str = "NS/D5W 100 mL"
        else:
            if weight_kg >= 50:
                dose_str, interval_str = "1,000 mg (1 g)", "q6h (최대 4g/day)"
            else:
                mg = round((15.0 * weight_kg) / 50.0) * 50
                dose_str, interval_str = f"{mg:g} mg (15 mg/kg)", "q6h (최대 3g/day)"
            fluid_str = "프리믹스 100 mL"
        rate_str = "15분 (400 mL/hr)"
        renal_badge = (f"체중 {weight_kg:g}kg 기준 용량 산출", "ok")
        detail_note = "50kg 미만은 15 mg/kg (프로파세타몰 30 mg/kg)로 감량 적용"

    elif ctype == "weight_simple":
        if "fixed_dose" in sc:
            dose_str = sc["fixed_dose"]
        else:
            val = sc["mg_kg"] * weight_kg
            if "max_dose" in sc:
                val = min(sc["max_dose"], val)
            val = round(val / 50.0) * 50.0 if val >= 200 else round(val / 10.0) * 10.0
            dose_str = f"{val:g} {sc['unit']}"
        interval_str = sc["interval"]
        fluid_str = sc["fluid"]
        mins = sc["mins"]
        vol = _extract_ml(fluid_str)
        rate_str = f"{mins}분 ({vol / (mins / 60.0):.0f} mL/hr)" if vol else f"{mins}분 정주"
        if sc.get("renal_note"):
            renal_badge = (f"CrCl {crcl:g} 참고: {sc['renal_note']}", "warn" if crcl < 50 else "ok")
        else:
            renal_badge = (f"체중 {weight_kg:g}kg 기준 산출", "ok")
        detail_note = sc["label"]

    elif ctype == "renal_table":
        chosen = sc["rules"][-1]
        for min_crcl, d_s, iv_s, fl_s, mins, note in sc["rules"]:
            if crcl >= min_crcl:
                chosen = (min_crcl, d_s, iv_s, fl_s, mins, note)
                break
        min_crcl, dose_str, interval_str, fluid_str, mins, note = chosen
        vol = _extract_ml(fluid_str)
        rate_str = f"{mins}분 ({vol / (mins / 60.0):.0f} mL/hr)" if vol else f"{mins}분 정주"
        kind = "ok" if min_crcl == sc["rules"][0][0] else ("danger" if crcl < 15 else "warn")
        renal_badge = (f"CrCl {crcl:g} → {note}", kind)
        detail_note = sc["label"]

    else:  # fixed
        dose_str = sc["dose"]
        interval_str = sc["interval"]
        fluid_str = sc["fluid"]
        mins = sc["mins"]
        vol = _extract_ml(fluid_str)
        rate_str = f"{mins}분 ({vol / (mins / 60.0):.0f} mL/hr)" if (vol and mins > 0) else f"{mins}분 정주"
        renal_badge = ("표준 고정 용법", "ok")
        detail_note = sc["label"]

    order_text = (
        f"[{drug['name']} ({drug['brand']})]\n"
        f"{dose_str} + {fluid_str}\n"
        f"→ IV {interval_str} / {rate_str}"
    )

    return {
        "dose_str": dose_str,
        "interval_str": interval_str,
        "fluid_str": fluid_str,
        "rate_str": rate_str,
        "renal_badge": renal_badge,
        "detail_note": detail_note,
        "order_text": order_text,
    }


def calculate_sodium_correction(weight_kg, tbw_factor, serum_na, infusate_na, target_rate_hr):
    """Adrogue-Madias 공식 (MDCalc #480) 기반 저/고나트륨혈증 수액 교정 속도 계산."""
    tbw = weight_kg * tbw_factor
    delta_per_l = (infusate_na - serum_na) / (tbw + 1.0)
    if abs(delta_per_l) < 1e-6:
        raise ValueError("선택한 수액의 Na 농도가 현재 혈청 Na와 같아 변화가 없습니다.")
    rate_ml_hr = (target_rate_hr / abs(delta_per_l)) * 1000.0
    change_24h = target_rate_hr * 24.0
    return {
        "tbw": tbw,
        "delta_per_l": delta_per_l,
        "rate_ml_hr": rate_ml_hr,
        "change_24h": change_24h,
    }


def compute_icu_infusion(
    amp_dose,
    amp_unit,
    amp_vol,
    amp_count,
    fluid_vol,
    mix_mode,
    rate_unit,
    weight_kg,
    input_mode,
    input_value,
):
    """ICU 지속주입 약물의 최종 농도, 주입 속도(mL/hr), 환산 용량 및 Bag 소모량을 계산합니다."""
    if amp_dose <= 0 or amp_vol <= 0 or amp_count <= 0:
        raise ValueError("앰플 함량, 부피, 수량은 모두 0보다 커야 합니다.")
    if input_value <= 0:
        raise ValueError("용량 또는 주입 속도는 0보다 큰 값을 입력해주세요.")

    drug_vol = amp_vol * amp_count
    total_drug = amp_dose * amp_count

    if mix_mode == "undiluted" or fluid_vol <= 0:
        total_vol = drug_vol
    elif mix_mode == "add":
        total_vol = fluid_vol + drug_vol
    else:
        if drug_vol > fluid_vol:
            raise ValueError(f"약액 총 부피({drug_vol:g} mL)가 수액 부피({fluid_vol:g} mL)보다 큽니다.")
        total_vol = fluid_vol

    target_mass_unit = rate_unit.split("/")[0]
    if amp_unit == target_mass_unit:
        converted_drug = total_drug
    elif amp_unit == "mg" and target_mass_unit == "mcg":
        converted_drug = total_drug * 1000.0
    elif amp_unit == "mcg" and target_mass_unit == "mg":
        converted_drug = total_drug / 1000.0
    else:
        raise ValueError(f"단위 변환 불가: {amp_unit} ↔ {target_mass_unit}")

    conc = converted_drug / total_vol

    needs_weight = "/kg/" in rate_unit
    if needs_weight and weight_kg <= 0:
        raise ValueError("체중 기반 약물은 0보다 큰 체중(kg)을 입력해주세요.")

    per_min = rate_unit.endswith("/min")
    time_factor = 60.0 if per_min else 1.0
    weight_factor = weight_kg if needs_weight else 1.0

    if input_mode == "dose":
        dose_rate = input_value
        dose_per_hr = dose_rate * weight_factor * time_factor
        ml_hr = dose_per_hr / conc
    else:
        ml_hr = input_value
        dose_per_hr = ml_hr * conc
        dose_rate = dose_per_hr / (weight_factor * time_factor)

    bag_hours = total_vol / ml_hr if ml_hr > 0 else 0.0
    bags_per_day = 24.0 / bag_hours if bag_hours > 0 else 0.0

    return {
        "total_drug": total_drug,
        "drug_vol": drug_vol,
        "total_vol": total_vol,
        "conc": conc,
        "conc_unit": f"{target_mass_unit}/mL",
        "ml_hr": ml_hr,
        "dose_rate": dose_rate,
        "bag_hours": bag_hours,
        "bags_per_day": bags_per_day,
    }


def add_hover(widget, normal_bg, hover_bg, normal_fg=None, hover_fg=None):
    def on_enter(event):
        if str(widget["state"]) != "disabled":
            widget.configure(bg=hover_bg)
            if hover_fg is not None:
                widget.configure(fg=hover_fg)

    def on_leave(event):
        if str(widget["state"]) != "disabled":
            widget.configure(bg=normal_bg)
            if normal_fg is not None:
                widget.configure(fg=normal_fg)

    widget.bind("<Enter>", on_enter, add="+")
    widget.bind("<Leave>", on_leave, add="+")


def ease_out_cubic(t):
    return 1.0 - (1.0 - t) ** 3


def ease_in_out_cubic(t):
    return 4.0 * (t ** 3) if t < 0.5 else 1.0 - ((-2.0 * t + 2.0) ** 3) / 2.0


def run_smooth_anim(host, duration_s, on_frame, on_done=None, easing=ease_out_cubic, job_holder=None):
    """time.perf_counter() 기반 고프레임(최대 ~60fps) 보간 애니메이션 엔진."""
    if job_holder is not None and job_holder[0] is not None:
        try:
            host.after_cancel(job_holder[0])
        except Exception:
            pass
        job_holder[0] = None

    start_time = time.perf_counter()

    def tick():
        elapsed = time.perf_counter() - start_time
        t = min(1.0, elapsed / duration_s) if duration_s > 0 else 1.0
        on_frame(easing(t))
        if t < 1.0:
            job = host.after(8, tick)
            if job_holder is not None:
                job_holder[0] = job
        else:
            if job_holder is not None:
                job_holder[0] = None
            if on_done:
                on_done()

    job = host.after(8, tick)
    if job_holder is not None:
        job_holder[0] = job
    return job


# ==============================================================================
# iOS 스타일 슬라이드 토글 스위치 (Toggle Switch)
# ==============================================================================
class ToggleSwitch(tk.Canvas):
    def __init__(
        self,
        parent,
        variable=None,
        command=None,
        width=36,
        height=19,
        bg=None,
        off_color=None,
        on_color=None,
        knob_color="#FFFFFF",
    ):
        bg = COLORS["bg"] if bg is None else bg
        off_color = COLORS["toggle_off"] if off_color is None else off_color
        on_color = COLORS["toggle_on"] if on_color is None else on_color
        super().__init__(
            parent,
            width=width,
            height=height,
            bg=bg,
            highlightthickness=0,
            bd=0,
            cursor="hand2",
        )
        self.variable = variable if variable is not None else tk.BooleanVar(value=False)
        self.command = command
        self.w = width
        self.h = height
        self.off_color = off_color
        self.on_color = on_color
        self.knob_color = knob_color
        self.pad = 2
        self.knob_d = height - self.pad * 2
        self.min_x = self.pad
        self.max_x = width - self.knob_d - self.pad
        self.curr_x = self.max_x if self.variable.get() else self.min_x
        self._anim_holder = [None]

        self._draw_static()
        self.bind("<Button-1>", lambda e: self.toggle())

    def _draw_static(self):
        r = self.h
        color = self.on_color if self.variable.get() else self.off_color
        self.track_left = self.create_oval(0, 0, r, r, fill=color, outline="")
        self.track_right = self.create_oval(self.w - r, 0, self.w, r, fill=color, outline="")
        self.track_mid = self.create_rectangle(r / 2, 0, self.w - r / 2, r, fill=color, outline="")
        self.knob = self.create_oval(
            self.curr_x,
            self.pad,
            self.curr_x + self.knob_d,
            self.pad + self.knob_d,
            fill=self.knob_color,
            outline="",
        )

    def _set_track_color(self, color):
        self.itemconfigure(self.track_left, fill=color)
        self.itemconfigure(self.track_right, fill=color)
        self.itemconfigure(self.track_mid, fill=color)

    def toggle(self):
        new_state = not self.variable.get()
        self.variable.set(new_state)
        self._set_track_color(self.on_color if new_state else self.off_color)
        target_x = self.max_x if new_state else self.min_x
        self._animate_to(target_x)
        if self.command:
            self.command()

    def _animate_to(self, target_x):
        start_x = self.curr_x
        dist = target_x - start_x

        def on_frame(p):
            new_x = start_x + dist * p
            dx = new_x - self.curr_x
            if dx:
                self.move(self.knob, dx, 0)
                self.curr_x = new_x

        run_smooth_anim(self, 0.14, on_frame, None, ease_out_cubic, self._anim_holder)


# ==============================================================================
# 모드 전환용 스켈레톤 오버레이 (창 리사이즈 트랜지션을 부드럽게 처리)
# ==============================================================================
class SkeletonOverlay(tk.Frame):
    def __init__(self, parent, mode="icu"):
        super().__init__(parent, bg=COLORS["bg"])
        self._build(mode)

    def _bar(self, parent, h=14, bg=None, pady=(0, 8), fill="x"):
        if bg is None:
            bg = COLORS["skeleton"]
        f = tk.Frame(parent, bg=bg, height=h)
        f.pack(fill=fill, pady=pady)
        f.pack_propagate(False)
        return f

    def _build(self, mode):
        # 상단 탭 스켈레톤
        self._bar(self, h=30, bg=COLORS["skeleton"], pady=(4, 8)).pack_configure(padx=12)

        if mode == "icu":
            cols = tk.Frame(self, bg=COLORS["bg"])
            cols.pack(expand=True, fill="both", padx=12, pady=(0, 8))
            cols.columnconfigure(0, weight=1)
            cols.columnconfigure(1, weight=1)
            cols.rowconfigure(0, weight=1)

            for c in (0, 1):
                card = tk.Frame(cols, bg=COLORS["card"], highlightbackground=COLORS["border"], highlightthickness=1, padx=14, pady=14)
                card.grid(row=0, column=c, sticky="nsew", padx=(0, 5) if c == 0 else (5, 0))
                self._bar(card, h=20, pady=(0, 10))
                self._bar(card, h=12, bg=COLORS["skeleton_soft"], pady=(0, 14))
                self._bar(card, h=32, pady=(0, 10))
                self._bar(card, h=32, pady=(0, 10))
                self._bar(card, h=48, bg=COLORS["primary_soft"], pady=(8, 0))

        else:
            card = tk.Frame(self, bg=COLORS["card"], highlightbackground=COLORS["border"], highlightthickness=1, padx=14, pady=14)
            card.pack(fill="both", expand=True, padx=12, pady=(0, 10))
            self._bar(card, h=54, bg=COLORS["skeleton_soft"], pady=(0, 12))
            for _ in range(4):
                self._bar(card, h=36, pady=(0, 8))


# ==============================================================================
# Push Left / Right 슬라이드 전환 탭 컨테이너
# ==============================================================================
class SlidingTabView(tk.Frame):
    def __init__(self, parent, on_change=None):
        super().__init__(parent, bg=COLORS["bg"])
        self.on_change = on_change
        self.tabs = []
        self.current_index = 0
        self._anim_holder = [None]
        self._anim_outgoing = None

        self.tab_bar = tk.Frame(
            self,
            bg=COLORS["tab_bar"],
            highlightbackground=COLORS["border_strong"],
            highlightcolor=COLORS["border_strong"],
            highlightthickness=1,
            padx=2,
            pady=2,
        )
        self.tab_bar.pack(fill="x", padx=10, pady=(2, 4))

        self.viewport = tk.Frame(self, bg=COLORS["bg"])
        self.viewport.pack(expand=True, fill="both")

    def add_tab(self, title):
        idx = len(self.tabs)
        self.tab_bar.columnconfigure(idx, weight=1, uniform="tab_col")

        btn = tk.Button(
            self.tab_bar,
            text=title,
            font=(FONT_FAMILY, 8, "bold"),
            bd=0,
            relief="flat",
            cursor="hand2",
            pady=6,
            command=lambda i=idx: self.select(i),
        )
        btn.grid(row=0, column=idx, sticky="nsew", padx=1)

        def on_enter(e, i=idx, b=btn):
            if i != self.current_index:
                b.configure(bg=COLORS["tab_inactive_hover"], fg=COLORS["tab_inactive_hover_fg"])

        def on_leave(e, i=idx, b=btn):
            if i != self.current_index:
                b.configure(bg=COLORS["tab_inactive_bg"], fg=COLORS["tab_inactive_fg"])

        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

        frame = tk.Frame(self.viewport, bg=COLORS["bg"])
        self.tabs.append((btn, frame))

        if idx == 0:
            frame.place(relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
        self._refresh_tab_styles()
        return frame

    def _refresh_tab_styles(self):
        for i, (btn, _) in enumerate(self.tabs):
            if i == self.current_index:
                btn.configure(
                    bg=COLORS["tab_active_bg"],
                    fg=COLORS["tab_active_fg"],
                    activebackground=COLORS["tab_active_hover"],
                    activeforeground=COLORS["tab_active_fg"],
                )
            else:
                btn.configure(
                    bg=COLORS["tab_inactive_bg"],
                    fg=COLORS["tab_inactive_fg"],
                    activebackground=COLORS["tab_inactive_hover"],
                    activeforeground=COLORS["tab_inactive_hover_fg"],
                )

    def select(self, new_index, animate=True):
        if new_index < 0 or new_index >= len(self.tabs):
            return
        if new_index == self.current_index and self._anim_holder[0] is None:
            return

        if self._anim_holder[0] is not None:
            try:
                self.after_cancel(self._anim_holder[0])
            except Exception:
                pass
            self._anim_holder[0] = None
            if self._anim_outgoing is not None:
                self._anim_outgoing.place_forget()
                self._anim_outgoing = None
            _, curr_frame = self.tabs[self.current_index]
            curr_frame.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

        old_index = self.current_index
        self.current_index = new_index
        self._refresh_tab_styles()

        _, old_frame = self.tabs[old_index]
        _, new_frame = self.tabs[new_index]

        if not animate or old_index == new_index:
            old_frame.place_forget()
            new_frame.place(relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
            if self.on_change:
                self.on_change(new_index)
            return

        direction = 1 if new_index > old_index else -1
        self._anim_outgoing = old_frame

        vw = self.viewport.winfo_width()
        vh = self.viewport.winfo_height()
        use_px = vw > 20 and vh > 20

        if use_px:
            new_frame.place(x=direction * vw, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
        else:
            new_frame.place(relx=float(direction), rely=0.0, relwidth=1.0, relheight=1.0)
        new_frame.lift()
        self.viewport.update_idletasks()

        def on_frame(p):
            if use_px:
                old_frame.place(x=int(-direction * vw * p), y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
                new_frame.place(x=int(direction * vw * (1.0 - p)), y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
            else:
                old_frame.place(relx=-direction * p, rely=0.0, relwidth=1.0, relheight=1.0)
                new_frame.place(relx=direction * (1.0 - p), rely=0.0, relwidth=1.0, relheight=1.0)

        def on_done():
            old_frame.place_forget()
            new_frame.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
            self._anim_outgoing = None
            if self.on_change:
                self.on_change(new_index)

        run_smooth_anim(self, 0.22, on_frame, on_done, ease_in_out_cubic, self._anim_holder)


# ==============================================================================
# 커스텀 팝업 미니 달력
# ==============================================================================
class MiniCalendar(tk.Toplevel):
    def __init__(self, parent, target_entry):
        super().__init__(parent)
        self.target_entry = target_entry
        self.overrideredirect(True)
        self.attributes("-topmost", True)
        self.attributes("-alpha", 0.0)
        self.configure(bg=COLORS["border_strong"])

        x = target_entry.winfo_rootx()
        y = target_entry.winfo_rooty() + target_entry.winfo_height() + 4
        self.geometry(f"+{x}+{y}")

        text = target_entry.get().replace("-", "").replace(".", "").replace("/", "").strip()
        try:
            self.year, self.month, self.day = int(text[:4]), int(text[4:6]), int(text[6:8])
            date(self.year, self.month, self.day)
        except Exception:
            today = date.today()
            self.year, self.month, self.day = today.year, today.month, today.day

        self.start_year_range = self.year - 5
        self.render_days()
        self.bind("<FocusOut>", lambda e: self.animate_fade_out(self.destroy))
        self.bind("<Escape>", lambda e: self.animate_fade_out(self.destroy))
        self.focus_set()
        self.animate_fade_in()

    def animate_fade_in(self):
        try:
            alpha = self.attributes("-alpha")
            if alpha < 1.0:
                self.attributes("-alpha", min(1.0, alpha + 0.25))
                self.after(18, self.animate_fade_in)
        except tk.TclError:
            pass

    def animate_fade_out(self, callback):
        try:
            alpha = self.attributes("-alpha")
            if alpha > 0.0:
                self.attributes("-alpha", max(0.0, alpha - 0.25))
                self.after(18, lambda: self.animate_fade_out(callback))
            else:
                callback()
        except tk.TclError:
            pass

    def view_transition_effect(self, target_func):
        self.attributes("-alpha", 0.6)
        target_func()
        self.after(40, lambda: self.attributes("-alpha", 1.0))

    def _build_header(self, frame, title_text, prev_cmd, title_cmd, next_cmd):
        header = tk.Frame(frame, bg=COLORS["primary"], pady=5)
        header.pack(fill="x")

        btn_prev = tk.Button(
            header, text="◀", bg=COLORS["primary"], fg="white",
            activebackground=COLORS["primary_hover"], activeforeground="white",
            bd=0, font=(FONT_FAMILY, 9, "bold"), cursor="hand2", padx=8,
            command=lambda: self.view_transition_effect(prev_cmd),
        )
        btn_prev.pack(side="left", padx=4)
        add_hover(btn_prev, COLORS["primary"], COLORS["primary_hover"])

        lbl_title = tk.Label(
            header, text=title_text, bg=COLORS["primary"], fg="white",
            font=(FONT_FAMILY, 10, "bold"), cursor="hand2",
        )
        lbl_title.pack(side="left", expand=True)
        lbl_title.bind("<Button-1>", lambda e: self.view_transition_effect(title_cmd))

        btn_next = tk.Button(
            header, text="▶", bg=COLORS["primary"], fg="white",
            activebackground=COLORS["primary_hover"], activeforeground="white",
            bd=0, font=(FONT_FAMILY, 9, "bold"), cursor="hand2", padx=8,
            command=lambda: self.view_transition_effect(next_cmd),
        )
        btn_next.pack(side="right", padx=4)
        add_hover(btn_next, COLORS["primary"], COLORS["primary_hover"])

    def render_days(self):
        for widget in self.winfo_children():
            widget.destroy()
        frame = tk.Frame(self, bg=COLORS["card"])
        frame.pack(fill="both", expand=True, padx=1, pady=1)

        self._build_header(
            frame, f"{self.year}년 {self.month}월",
            self.prev_month, self.render_months, self.next_month,
        )

        cal_frame = tk.Frame(frame, bg=COLORS["card"])
        cal_frame.pack(fill="both", expand=True, padx=6, pady=6)
        for i in range(7):
            cal_frame.columnconfigure(i, weight=1, uniform="cal_col")

        days = ["일", "월", "화", "수", "목", "금", "토"]
        for i, d in enumerate(days):
            fg_color = "#EF4444" if i == 0 else COLORS["saturday"] if i == 6 else COLORS["text_muted"]
            tk.Label(
                cal_frame, text=d, bg=COLORS["card"], fg=fg_color,
                font=(FONT_FAMILY, 9, "bold"),
            ).grid(row=0, column=i, pady=(2, 6))

        cal_gen = calendar.Calendar(firstweekday=6)
        month_days = cal_gen.monthdayscalendar(self.year, self.month)
        for r, week in enumerate(month_days):
            for c, day in enumerate(week):
                if day != 0:
                    is_selected = day == self.day
                    fg_color = "white" if is_selected else (
                        "#EF4444" if c == 0 else COLORS["saturday"] if c == 6 else COLORS["text"]
                    )
                    bg_color = COLORS["primary"] if is_selected else COLORS["card"]
                    hover_bg = COLORS["primary_hover"] if is_selected else COLORS["primary_soft"]
                    btn = tk.Button(
                        cal_frame, text=str(day), fg=fg_color, bg=bg_color,
                        activebackground=hover_bg, activeforeground=fg_color,
                        bd=0, font=(FONT_FAMILY, 9, "bold" if is_selected else "normal"),
                        cursor="hand2", command=lambda d=day: self.select_date(d),
                    )
                    btn.grid(row=r + 1, column=c, sticky="nsew", ipadx=6, ipady=4, padx=1, pady=1)
                    add_hover(btn, bg_color, hover_bg)

    def render_months(self):
        for widget in self.winfo_children():
            widget.destroy()
        frame = tk.Frame(self, bg=COLORS["card"])
        frame.pack(fill="both", expand=True, padx=1, pady=1)

        self._build_header(
            frame, f"{self.year}년",
            self.prev_year, self.render_years, self.next_year,
        )

        m_frame = tk.Frame(frame, bg=COLORS["card"])
        m_frame.pack(fill="both", expand=True, padx=8, pady=14)
        for i in range(4):
            m_frame.columnconfigure(i, weight=1, uniform="m_col")
        for i in range(3):
            m_frame.rowconfigure(i, weight=1, uniform="m_row")

        for m in range(1, 13):
            r, c = divmod(m - 1, 4)
            is_selected = m == self.month
            bg_color = COLORS["primary"] if is_selected else COLORS["card"]
            fg_color = "white" if is_selected else COLORS["text"]
            hover_bg = COLORS["primary_hover"] if is_selected else COLORS["primary_soft"]
            btn = tk.Button(
                m_frame, text=f"{m}월", bg=bg_color, fg=fg_color,
                activebackground=hover_bg, activeforeground=fg_color,
                bd=0, font=(FONT_FAMILY, 9, "bold"), cursor="hand2",
                command=lambda selected_m=m: self.select_month_view(selected_m),
            )
            btn.grid(row=r, column=c, sticky="nsew", ipadx=10, ipady=10, padx=2, pady=2)
            add_hover(btn, bg_color, hover_bg)

    def render_years(self):
        for widget in self.winfo_children():
            widget.destroy()
        frame = tk.Frame(self, bg=COLORS["card"])
        frame.pack(fill="both", expand=True, padx=1, pady=1)

        self._build_header(
            frame, f"{self.start_year_range} - {self.start_year_range + 11}",
            self.prev_year_range, self.render_months, self.next_year_range,
        )

        y_frame = tk.Frame(frame, bg=COLORS["card"])
        y_frame.pack(fill="both", expand=True, padx=8, pady=14)
        for i in range(4):
            y_frame.columnconfigure(i, weight=1, uniform="y_col")
        for i in range(3):
            y_frame.rowconfigure(i, weight=1, uniform="y_row")

        for i in range(12):
            r, c = divmod(i, 4)
            dy = self.start_year_range + i
            is_selected = dy == self.year
            bg_color = COLORS["primary"] if is_selected else COLORS["card"]
            fg_color = "white" if is_selected else COLORS["text"]
            hover_bg = COLORS["primary_hover"] if is_selected else COLORS["primary_soft"]
            btn = tk.Button(
                y_frame, text=str(dy), bg=bg_color, fg=fg_color,
                activebackground=hover_bg, activeforeground=fg_color,
                bd=0, font=(FONT_FAMILY, 9, "bold"), cursor="hand2",
                command=lambda y=dy: self.select_year_view(y),
            )
            btn.grid(row=r, column=c, sticky="nsew", ipadx=6, ipady=10, padx=2, pady=2)
            add_hover(btn, bg_color, hover_bg)

    def prev_month(self):
        self.month -= 1
        if self.month == 0:
            self.month, self.year = 12, self.year - 1
        self.render_days()

    def next_month(self):
        self.month += 1
        if self.month == 13:
            self.month, self.year = 1, self.year + 1
        self.render_days()

    def prev_year(self):
        self.year -= 1
        self.render_months()

    def next_year(self):
        self.year += 1
        self.render_months()

    def prev_year_range(self):
        self.start_year_range -= 12
        self.render_years()

    def next_year_range(self):
        self.start_year_range += 12
        self.render_years()

    def select_year_view(self, y):
        self.year = y
        self.view_transition_effect(self.render_months)

    def select_month_view(self, m):
        self.month = m
        self.view_transition_effect(self.render_days)

    def select_date(self, day):
        formatted_date = f"{self.year}-{self.month:02d}-{day:02d}"
        self.target_entry.delete(0, tk.END)
        self.target_entry.insert(0, formatted_date)
        self.animate_fade_out(self.destroy)


# ==============================================================================
# ICU 2단 약물 계산 패널 (스크롤바 없는 한눈에 보기 + 핑퐁 슬라이드/스냅용)
# ==============================================================================
class ICUDrugPanel(tk.Frame):
    def __init__(self, parent, icu_view):
        super().__init__(parent, bg=COLORS["bg"])
        self.icu = icu_view
        self.app = icu_view.app
        self.drug = None
        self.input_mode = tk.StringVar(value="dose")
        self.mix_mode = tk.StringVar(value="subtract")
        self._last_calc_result = None
        self._last_order_text = ""

        self._build_ui()

    def _build_ui(self):
        grid_host = tk.Frame(self, bg=COLORS["bg"])
        grid_host.pack(expand=True, fill="both", padx=12, pady=(2, 10))
        grid_host.columnconfigure(0, weight=11, uniform="icu_col")
        grid_host.columnconfigure(1, weight=10, uniform="icu_col")
        grid_host.rowconfigure(0, weight=1)

        # ---------------- 좌측 컬럼: 약물 정보 & 원내 제형/조제 ----------------
        left_slot = tk.Frame(grid_host, bg=COLORS["bg"])
        left_slot.grid(row=0, column=0, sticky="nsew", padx=(0, 5))
        left_card = tk.Frame(
            left_slot, bg=COLORS["card"],
            highlightbackground=COLORS["border"], highlightcolor=COLORS["border"],
            highlightthickness=1, padx=14, pady=12,
        )
        left_card.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
        self.left_card = left_card

        hdr = tk.Frame(left_card, bg=COLORS["card"])
        hdr.pack(fill="x")
        self.lbl_drug_title = tk.Label(hdr, text="", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 11, "bold"))
        self.lbl_drug_title.pack(side="left")
        self.lbl_drug_cat = tk.Label(
            hdr, text="", bg=COLORS["primary_soft"], fg=COLORS["primary"],
            font=(FONT_FAMILY, 8, "bold"), padx=6, pady=1,
        )
        self.lbl_drug_cat.pack(side="right")

        self.lbl_drug_note = tk.Label(
            left_card, text="", bg=COLORS["card"], fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 8), anchor="w", justify="left", wraplength=325,
        )
        self.lbl_drug_note.pack(fill="x", pady=(3, 10))

        form = tk.Frame(left_card, bg=COLORS["card"])
        form.pack(fill="x")

        # 1앰플 제형
        tk.Label(form, text="1앰플 제형", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9)).grid(row=0, column=0, sticky="w", pady=5, padx=(0, 8))
        amp_box = tk.Frame(form, bg=COLORS["card"])
        amp_box.grid(row=0, column=1, sticky="w", pady=5)

        self.amp_dose_var = tk.StringVar()
        self.amp_dose_entry = ttk.Entry(amp_box, textvariable=self.amp_dose_var, width=7, font=(FONT_FAMILY, 9), style="Clean.TEntry", justify="center")
        self.amp_dose_entry.pack(side="left")

        self.amp_unit_var = tk.StringVar()
        self.amp_unit_cb = ttk.Combobox(amp_box, textvariable=self.amp_unit_var, values=["mg", "mcg", "U"], state="readonly", width=4, font=(FONT_FAMILY, 9), style="Clean.TCombobox")
        self.amp_unit_cb.pack(side="left", padx=(4, 5))
        self.amp_unit_cb.bind("<<ComboboxSelected>>", lambda e: self.recalculate())

        tk.Label(amp_box, text="/", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 9, "bold")).pack(side="left", padx=(0, 5))
        self.amp_vol_var = tk.StringVar()
        self.amp_vol_entry = ttk.Entry(amp_box, textvariable=self.amp_vol_var, width=5, font=(FONT_FAMILY, 9), style="Clean.TEntry", justify="center")
        self.amp_vol_entry.pack(side="left")
        tk.Label(amp_box, text="mL", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8)).pack(side="left", padx=(3, 0))

        # 수량 · 수액
        tk.Label(form, text="수량 · 수액", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9)).grid(row=1, column=0, sticky="w", pady=5, padx=(0, 8))
        cnt_box = tk.Frame(form, bg=COLORS["card"])
        cnt_box.grid(row=1, column=1, sticky="w", pady=5)

        self.app.create_button(cnt_box, "-", lambda: self._step_amp_count(-1), "secondary", padx=7, pady=1).pack(side="left")
        self.amp_count_var = tk.StringVar()
        self.amp_count_entry = ttk.Entry(cnt_box, textvariable=self.amp_count_var, width=4, font=(FONT_FAMILY, 9), style="Clean.TEntry", justify="center")
        self.amp_count_entry.pack(side="left", padx=4)
        self.app.create_button(cnt_box, "+", lambda: self._step_amp_count(1), "secondary", padx=7, pady=1).pack(side="left")
        tk.Label(cnt_box, text="Amp", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8)).pack(side="left", padx=(4, 8))

        self.fluid_name_var = tk.StringVar()
        self.fluid_name_cb = ttk.Combobox(
            cnt_box, textvariable=self.fluid_name_var,
            values=["5% DW", "NS", "H/S", "원액"], width=7, font=(FONT_FAMILY, 9), style="Clean.TCombobox",
        )
        self.fluid_name_cb.pack(side="left")
        self.fluid_name_cb.bind("<<ComboboxSelected>>", lambda e: self._on_fluid_name_change())

        # 수액 부피 + 프리셋
        tk.Label(form, text="수액 부피", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9)).grid(row=2, column=0, sticky="w", pady=5, padx=(0, 8))
        vol_box = tk.Frame(form, bg=COLORS["card"])
        vol_box.grid(row=2, column=1, sticky="w", pady=5)

        self.fluid_vol_var = tk.StringVar()
        self.fluid_vol_entry = ttk.Entry(vol_box, textvariable=self.fluid_vol_var, width=6, font=(FONT_FAMILY, 9), style="Clean.TEntry", justify="center")
        self.fluid_vol_entry.pack(side="left")
        tk.Label(vol_box, text="mL", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8)).pack(side="left", padx=(2, 5))

        for v_lbl, v_num in [("원액", 0), ("50", 50), ("100", 100), ("250", 250), ("500", 500)]:
            b = self.app.create_button(
                vol_box, v_lbl, lambda val=v_num: self._set_fluid_preset(val),
                "ghost", padx=5, pady=1,
            )
            b.configure(font=(FONT_FAMILY, 8, "bold"))
            b.pack(side="left", padx=1)

        # 혼합 방식
        mix_row = tk.Frame(left_card, bg=COLORS["card"])
        mix_row.pack(fill="x", pady=(8, 6))
        ttk.Radiobutton(
            mix_row, text="약액만큼 빼고 추가", variable=self.mix_mode, value="subtract",
            command=self.recalculate, style="Card.TRadiobutton",
        ).pack(side="left", padx=(0, 8))
        ttk.Radiobutton(
            mix_row, text="그대로 추가", variable=self.mix_mode, value="add",
            command=self.recalculate, style="Card.TRadiobutton",
        ).pack(side="left", padx=(0, 8))
        ttk.Radiobutton(
            mix_row, text="원액", variable=self.mix_mode, value="undiluted",
            command=self.recalculate, style="Card.TRadiobutton",
        ).pack(side="left")

        # 최종 농도 미리보기
        conc_bar = tk.Frame(left_card, bg=COLORS["secondary"], highlightbackground=COLORS["border"], highlightthickness=1)
        conc_bar.pack(fill="x", pady=(4, 10))
        self.lbl_conc_preview = tk.Label(
            conc_bar, text="최종 농도: -", bg=COLORS["secondary"], fg=COLORS["text"],
            font=(FONT_FAMILY, 8, "bold"), pady=5,
        )
        self.lbl_conc_preview.pack()

        # 원내 기준 저장 / 표준 복원
        save_row = tk.Frame(left_card, bg=COLORS["card"])
        save_row.pack(side="bottom", fill="x")
        self.btn_save_preset = self.app.create_button(
            save_row, "💾 원내 기본값 저장", self._save_current_as_preset, "ghost", padx=9, pady=4
        )
        self.btn_save_preset.configure(font=(FONT_FAMILY, 8, "bold"))
        self.btn_save_preset.pack(side="left", expand=True, fill="x", padx=(0, 6))

        self.btn_reset_preset = self.app.create_button(
            save_row, "↺ 표준 복원", self._reset_current_preset, "secondary", padx=9, pady=4
        )
        self.btn_reset_preset.configure(font=(FONT_FAMILY, 8, "bold"))
        self.btn_reset_preset.pack(side="left")

        # ---------------- 우측 컬럼: 양방향 계산 + 결과 강조 박스 ----------------
        right_slot = tk.Frame(grid_host, bg=COLORS["bg"])
        right_slot.grid(row=0, column=1, sticky="nsew", padx=(5, 0))
        right_col = tk.Frame(right_slot, bg=COLORS["bg"])
        right_col.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
        self.right_card = right_col

        calc_card = tk.Frame(
            right_col, bg=COLORS["card"],
            highlightbackground=COLORS["border"], highlightcolor=COLORS["border"],
            highlightthickness=1, padx=12, pady=8,
        )
        calc_card.pack(fill="x", pady=(0, 6))

        mode_bar = tk.Frame(calc_card, bg=COLORS["tab_bar"], padx=2, pady=2)
        mode_bar.pack(fill="x", pady=(0, 6))
        mode_bar.columnconfigure(0, weight=1)
        mode_bar.columnconfigure(1, weight=1)

        self.btn_mode_dose = tk.Button(
            mode_bar, text="용량 → mL/hr", font=(FONT_FAMILY, 8, "bold"),
            bd=0, relief="flat", cursor="hand2", pady=4,
            command=lambda: self._set_input_mode("dose"),
        )
        self.btn_mode_dose.grid(row=0, column=0, sticky="nsew", padx=1)

        self.btn_mode_rate = tk.Button(
            mode_bar, text="mL/hr → 용량 역산", font=(FONT_FAMILY, 8, "bold"),
            bd=0, relief="flat", cursor="hand2", pady=4,
            command=lambda: self._set_input_mode("rate"),
        )
        self.btn_mode_rate.grid(row=0, column=1, sticky="nsew", padx=1)

        inp_row = tk.Frame(calc_card, bg=COLORS["card"])
        inp_row.pack(anchor="center", pady=(0, 6))

        self.app.create_button(inp_row, "-", lambda: self._step_input(-1), "secondary", padx=9, pady=2).pack(side="left")
        self.main_input_var = tk.StringVar()
        self.main_input_entry = ttk.Entry(
            inp_row, textvariable=self.main_input_var, width=10,
            font=(FONT_FAMILY, 11, "bold"), style="Clean.TEntry", justify="center",
        )
        self.main_input_entry.pack(side="left", padx=5)
        self.app.create_button(inp_row, "+", lambda: self._step_input(1), "secondary", padx=9, pady=2).pack(side="left")

        self.lbl_input_unit = tk.Label(
            inp_row, text="", bg=COLORS["card"], fg=COLORS["primary"],
            font=(FONT_FAMILY, 8, "bold"),
        )
        self.lbl_input_unit.pack(side="left", padx=(6, 0))

        self.lbl_preset_unit = tk.Label(
            calc_card, text="용량 프리셋 (단위: -)", bg=COLORS["card"], fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 8, "bold"),
        )
        self.lbl_preset_unit.pack(anchor="center", pady=(2, 3))

        preset_row = tk.Frame(calc_card, bg=COLORS["card"])
        preset_row.pack(anchor="center")
        self.btn_min = self.app.create_button(preset_row, "min", lambda: self._apply_dose_preset("min"), "ghost", padx=7, pady=2)
        self.btn_start = self.app.create_button(preset_row, "시작", lambda: self._apply_dose_preset("start"), "ghost", padx=7, pady=2)
        self.btn_max = self.app.create_button(preset_row, "max", lambda: self._apply_dose_preset("max"), "ghost", padx=7, pady=2)
        for b in (self.btn_min, self.btn_start, self.btn_max):
            b.configure(font=(FONT_FAMILY, 8, "bold"))
            b.pack(side="left", padx=2)

        self.lbl_preset_rate_ref = tk.Label(
            calc_card, text="", bg=COLORS["card"], fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 8), justify="center",
        )
        self.lbl_preset_rate_ref.pack(anchor="center", pady=(4, 0))

        # 결과 강조 박스
        res_box = tk.Frame(
            right_col, bg=COLORS["primary_soft"],
            highlightbackground=COLORS["primary_border"], highlightcolor=COLORS["primary_border"],
            highlightthickness=1, padx=10, pady=8,
        )
        res_box.pack(expand=True, fill="both")

        res_top = tk.Frame(res_box, bg=COLORS["primary_soft"])
        res_top.pack(fill="x", pady=(0, 6))

        self.lbl_range_badge = tk.Label(
            res_top, text="권장 범위 확인", bg=COLORS["card"], fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 8, "bold"), padx=6, pady=2,
        )
        self.lbl_range_badge.pack(side="left")

        self.btn_copy_order = self.app.create_button(
            res_top, "📋 오더 복사", self._copy_order, "ghost", padx=7, pady=2
        )
        self.btn_copy_order.configure(font=(FONT_FAMILY, 8, "bold"))
        self.btn_copy_order.pack(side="right")

        metrics = tk.Frame(res_box, bg=COLORS["primary_soft"])
        metrics.pack(fill="x", pady=(0, 5))
        metrics.columnconfigure(0, weight=1)
        metrics.columnconfigure(1, weight=1)

        m_left = tk.Frame(metrics, bg=COLORS["card"], highlightbackground=COLORS["primary_border"], highlightthickness=1, pady=5)
        m_left.grid(row=0, column=0, sticky="nsew", padx=(0, 3))
        tk.Label(m_left, text="주입 속도", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8)).pack()
        self.lbl_res_rate = tk.Label(m_left, text="- mL/hr", bg=COLORS["card"], fg=COLORS["primary"], font=(FONT_FAMILY, 12, "bold"))
        self.lbl_res_rate.pack()

        m_right = tk.Frame(metrics, bg=COLORS["card"], highlightbackground=COLORS["primary_border"], highlightthickness=1, pady=5)
        m_right.grid(row=0, column=1, sticky="nsew", padx=(3, 0))
        tk.Label(m_right, text="환산 용량", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8)).pack()
        self.lbl_res_dose = tk.Label(m_right, text="-", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 11, "bold"))
        self.lbl_res_dose.pack()

        self.lbl_bag_info = tk.Label(
            res_box, text="", bg=COLORS["primary_soft"], fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 8), justify="center",
        )
        self.lbl_bag_info.pack(fill="x", pady=(0, 4))

        self.lbl_order_preview = tk.Label(
            res_box, text="", bg="#FFFFFF", fg=COLORS["text"],
            font=(FONT_FAMILY, 8), anchor="nw", justify="left", wraplength=290,
            padx=7, pady=5, highlightbackground=COLORS["border"], highlightthickness=1,
        )
        self.lbl_order_preview.pack(fill="x", pady=(0, 2))



        for entry in (self.amp_dose_entry, self.amp_vol_entry, self.amp_count_entry, self.fluid_vol_entry, self.main_input_entry):
            entry.bind("<KeyRelease>", lambda e: self.recalculate())
            entry.bind("<Return>", lambda e: self.recalculate(show_error=True))
            entry.bind("<KP_Enter>", lambda e: self.recalculate(show_error=True))

    def load_drug(self, drug):
        self.drug = drug
        self.lbl_drug_title.configure(text=f"{drug['name']} ({drug.get('display_eng', drug['eng'].split(' ')[0])})")
        self.lbl_drug_cat.configure(text=drug["category"])
        self.lbl_drug_note.configure(text=drug["note"])

        self.amp_dose_var.set(f"{drug['amp_dose']:g}")
        self.amp_unit_var.set(drug["amp_unit"])
        self.amp_vol_var.set(f"{drug['amp_vol']:g}")
        self.amp_count_var.set(str(int(drug["amp_count"])))
        locked = drug.get("locked_fluid")
        if locked:
            self.fluid_name_cb.configure(values=[locked], state="readonly")
            self.fluid_name_var.set(locked)
            if drug["mix_mode"] == "undiluted":
                drug["mix_mode"] = "subtract"
        else:
            self.fluid_name_cb.configure(values=["5% DW", "NS", "H/S", "원액"], state="normal")
            self.fluid_name_var.set(drug["fluid_name"])
        self.fluid_vol_var.set(f"{drug['fluid_vol']:g}")
        self.mix_mode.set(drug["mix_mode"])

        self.input_mode.set("dose")
        self._refresh_mode_buttons()
        self.main_input_var.set(f"{drug['start_dose']:g}")

        self.lbl_preset_unit.configure(text=f"권장 용량 프리셋 (단위: {drug['rate_unit']})")
        self.btn_min.configure(text=f"min {drug['min_dose']:g}")
        self.btn_start.configure(text=f"시작 {drug['start_dose']:g}")
        self.btn_max.configure(text=f"max {drug['max_dose']:g}")
        self.recalculate()

    def _on_fluid_name_change(self):
        if self.fluid_name_var.get() == "원액":
            self.fluid_vol_var.set("0")
            self.mix_mode.set("undiluted")
        elif self.mix_mode.get() == "undiluted":
            self.mix_mode.set("subtract")
            if self.fluid_vol_var.get().strip() in ("", "0"):
                self.fluid_vol_var.set("100")
        self.recalculate()

    def _set_fluid_preset(self, vol):
        locked = self.drug.get("locked_fluid") if self.drug else None
        if vol == 0 and locked:
            messagebox.showwarning("수액 제한", f"{self.drug['name']}은(는) 반드시 {locked}에 희석해야 합니다.")
            return
        self.fluid_vol_var.set(str(vol))
        if vol == 0:
            self.fluid_name_var.set("원액")
            self.mix_mode.set("undiluted")
        else:
            if locked:
                self.fluid_name_var.set(locked)
            elif self.fluid_name_var.get() == "원액":
                self.fluid_name_var.set("NS")
            if self.mix_mode.get() == "undiluted":
                self.mix_mode.set("subtract")
        self.recalculate()

    def _step_amp_count(self, delta):
        try:
            cur = int(float(self.amp_count_var.get().strip()))
        except ValueError:
            cur = 1
        self.amp_count_var.set(str(max(1, cur + delta)))
        self.recalculate()

    def _set_input_mode(self, mode):
        if self.input_mode.get() == mode:
            return
        self.input_mode.set(mode)
        self._refresh_mode_buttons()
        if self._last_calc_result:
            if mode == "rate":
                self.main_input_var.set(f"{self._last_calc_result['ml_hr']:.1f}")
            else:
                self.main_input_var.set(f"{self._last_calc_result['dose_rate']:.2f}".rstrip("0").rstrip("."))
        self.recalculate()

    def _refresh_mode_buttons(self):
        mode = self.input_mode.get()
        if mode == "dose":
            self.btn_mode_dose.configure(bg=COLORS["primary"], fg="#FFFFFF")
            self.btn_mode_rate.configure(bg=COLORS["tab_bar"], fg=COLORS["text_muted"])
            self.lbl_input_unit.configure(text=self.drug["rate_unit"] if self.drug else "")
        else:
            self.btn_mode_rate.configure(bg=COLORS["primary"], fg="#FFFFFF")
            self.btn_mode_dose.configure(bg=COLORS["tab_bar"], fg=COLORS["text_muted"])
            self.lbl_input_unit.configure(text="mL/hr")

    def _step_input(self, sign):
        if not self.drug:
            return
        try:
            cur = float(self.main_input_var.get().strip().replace(",", ""))
        except ValueError:
            cur = 0.0
        step = 1.0 if self.input_mode.get() == "rate" else self.drug.get("step", 0.1)
        nxt = max(0.01, round(cur + sign * step, 4))
        self.main_input_var.set(f"{nxt:g}")
        self.recalculate()

    def _apply_dose_preset(self, which):
        if not self.drug:
            return
        key = {"min": "min_dose", "start": "start_dose", "max": "max_dose"}[which]
        self.input_mode.set("dose")
        self._refresh_mode_buttons()
        self.main_input_var.set(f"{self.drug[key]:g}")
        self.recalculate()

    def _save_current_as_preset(self):
        if not self.drug:
            return
        try:
            amp_dose = float(self.amp_dose_var.get().strip())
            amp_vol = float(self.amp_vol_var.get().strip())
            amp_count = int(float(self.amp_count_var.get().strip()))
            fluid_vol = float(self.fluid_vol_var.get().strip() or "0")
            if amp_dose <= 0 or amp_vol <= 0 or amp_count <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("저장 오류", "제형 함량, 부피, 수량을 올바른 숫자로 입력해주세요.")
            return

        custom = {
            "amp_dose": amp_dose,
            "amp_unit": self.amp_unit_var.get(),
            "amp_vol": amp_vol,
            "amp_count": amp_count,
            "fluid_name": self.fluid_name_var.get().strip() or "NS",
            "fluid_vol": fluid_vol,
            "mix_mode": self.mix_mode.get(),
        }
        self.drug.update(custom)
        self.icu.user_presets[self.drug["id"]] = custom
        try:
            save_user_icu_presets(self.icu.user_presets)
            self.btn_save_preset.configure(text="저장됨 ✓", fg=COLORS["success"])
            self.app.root.after(1300, lambda: self.app._safe_btn_text(self.btn_save_preset, "💾 원내 기본값 저장", COLORS["primary"]))
        except Exception as e:
            messagebox.showerror("저장 오류", f"설정을 저장하지 못했습니다.\n{e}")

    def _reset_current_preset(self):
        if not self.drug:
            return
        drug_id = self.drug["id"]
        for base in DEFAULT_ICU_DRUGS:
            if base["id"] == drug_id:
                self.drug.update(copy.deepcopy(base))
                break
        if drug_id in self.icu.user_presets:
            del self.icu.user_presets[drug_id]
            try:
                save_user_icu_presets(self.icu.user_presets)
            except Exception:
                pass
        self.load_drug(self.drug)

    def recalculate(self, show_error=False):
        if not self.drug:
            return
        try:
            amp_dose = float(self.amp_dose_var.get().strip().replace(",", ""))
            amp_vol = float(self.amp_vol_var.get().strip().replace(",", ""))
            amp_count = float(self.amp_count_var.get().strip().replace(",", ""))
            fluid_vol = float((self.fluid_vol_var.get().strip() or "0").replace(",", ""))
            weight_kg = float((self.icu.weight_var.get().strip() or "0").replace(",", ""))
            inp_val = float(self.main_input_var.get().strip().replace(",", ""))

            res = compute_icu_infusion(
                amp_dose=amp_dose,
                amp_unit=self.amp_unit_var.get(),
                amp_vol=amp_vol,
                amp_count=amp_count,
                fluid_vol=fluid_vol,
                mix_mode=self.mix_mode.get(),
                rate_unit=self.drug["rate_unit"],
                weight_kg=weight_kg,
                input_mode=self.input_mode.get(),
                input_value=inp_val,
            )
        except ValueError as e:
            self._last_calc_result = None
            self.lbl_conc_preview.configure(text="입력값을 확인해주세요.")
            self.lbl_res_rate.configure(text="- mL/hr")
            self.lbl_res_dose.configure(text="-")
            self.lbl_bag_info.configure(text="")
            self.lbl_order_preview.configure(text="")
            self.lbl_preset_rate_ref.configure(text="")
            self.lbl_range_badge.configure(text="입력 대기", bg=COLORS["card"], fg=COLORS["text_muted"])
            if show_error:
                messagebox.showerror("입력 오류", str(e))
            return

        self._last_calc_result = res
        d = self.drug

        self.lbl_conc_preview.configure(
            text=f"총 {res['total_drug']:g} {self.amp_unit_var.get()}  |  최종 {res['total_vol']:g} mL  |  농도 {res['conc']:.2f} {res['conc_unit']}"
        )
        self.lbl_res_rate.configure(text=f"{res['ml_hr']:.1f} mL/hr")
        dose_fmt = f"{res['dose_rate']:.2f}".rstrip("0").rstrip(".")
        self.lbl_res_dose.configure(text=f"{dose_fmt} {d['rate_unit']}")
        self.lbl_bag_info.configure(
            text=f"Bag당 약 {res['bag_hours']:.1f}시간 유지  ·  일일 {res['bags_per_day']:.2f} Bag/day"
        )

        # 현재 조제·체중 기준 min/시작/max의 환산 속도(mL/hr)도 함께 표시해 단위 혼동 방지
        time_f = 60.0 if d["rate_unit"].endswith("/min") else 1.0
        wt_f = weight_kg if ("/kg/" in d["rate_unit"]) else 1.0
        min_ml = (d["min_dose"] * wt_f * time_f) / res["conc"]
        start_ml = (d["start_dose"] * wt_f * time_f) / res["conc"]
        max_ml = (d["max_dose"] * wt_f * time_f) / res["conc"]
        self.lbl_preset_rate_ref.configure(
            text=f"환산 속도: min {min_ml:.1f} · 시작 {start_ml:.1f} · max {max_ml:.1f} mL/hr"
        )

        dose_val = res["dose_rate"]
        u = d["rate_unit"]
        if dose_val < d["min_dose"]:
            self.lbl_range_badge.configure(text=f"최소 미만 (< {d['min_dose']:g} {u})", bg=COLORS["warning_soft"], fg=COLORS["warning"])
        elif dose_val > d["max_dose"]:
            self.lbl_range_badge.configure(text=f"⚠ 최대 초과 (> {d['max_dose']:g} {u})", bg=COLORS["danger_soft"], fg=COLORS["danger"])
        else:
            self.lbl_range_badge.configure(text=f"✓ 권장 범위 ({d['min_dose']:g}~{d['max_dose']:g} {u})", bg=COLORS["success_soft"], fg=COLORS["success"])

        fluid_nm = self.fluid_name_var.get().strip() or "NS"
        if self.mix_mode.get() == "undiluted" or fluid_vol <= 0:
            mix_str = f"{d['name']} {amp_dose:g}{self.amp_unit_var.get()}/{amp_vol:g}mL × {int(amp_count)} (원액, 총 {res['total_vol']:g}mL)"
        else:
            mode_txt = "약액빼고 MIX" if self.mix_mode.get() == "subtract" else "그대로 MIX"
            mix_str = f"{fluid_nm} {fluid_vol:g}mL + {d['name']} {amp_dose:g}{self.amp_unit_var.get()}×{int(amp_count)} ({mode_txt}, 총 {res['total_vol']:g}mL)"

        wt_str = f" / {weight_kg:g}kg" if d["weight_based"] else ""
        self._last_order_text = f"{mix_str}\n→ IVS {res['ml_hr']:.1f} mL/hr ({dose_fmt} {d['rate_unit']}{wt_str})"
        self.lbl_order_preview.configure(text=self._last_order_text)

    def _copy_order(self):
        if not self._last_order_text:
            return
        self.app.root.clipboard_clear()
        self.app.root.clipboard_append(self._last_order_text)
        self.app.root.update()
        self.btn_copy_order.configure(text="복사됨 ✓", fg=COLORS["success"])
        self.app.root.after(1200, lambda: self.app._safe_btn_text(self.btn_copy_order, "📋 오더 복사", COLORS["primary"]))




# ==============================================================================
# 중환자실 (ICU) 메인 뷰: 카테고리 Push Left/Right + 약물 Scroll Snap
# ==============================================================================
class ICUCalculatorView(tk.Frame):
    CATEGORIES = ["전체", "승압제", "진정·진통", "심혈관", "혈당·기타"]

    def __init__(self, parent, app):
        super().__init__(parent, bg=COLORS["bg"])
        self.app = app
        self.user_presets = load_user_icu_presets()
        self.drugs = self._build_merged_drugs()
        self.filtered_drugs = list(self.drugs)
        self.current_drug = self.drugs[0]
        self.cat_index = 0
        self.active_infusions = {}

        # 핑퐁 2-슬롯 애니메이션 상태
        self.active_slot = 0
        self._anim_holder = [None]
        self._anim_outgoing = None

        self._build_ui()
        self.slots[0].load_drug(self.current_drug)
        self.slots[0].place(relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

    def _build_merged_drugs(self):
        merged = []
        for base in DEFAULT_ICU_DRUGS:
            item = copy.deepcopy(base)
            custom = self.user_presets.get(item["id"])
            if isinstance(custom, dict):
                for k in ("amp_dose", "amp_unit", "amp_vol", "amp_count", "fluid_name", "fluid_vol", "mix_mode"):
                    if k in custom:
                        item[k] = custom[k]
            merged.append(item)
        merged.sort(key=lambda d: d["name"])
        return merged

    def _build_ui(self):
        # 1) 상단 카테고리 탭 바 (Push Left / Right)
        tab_bar = tk.Frame(
            self,
            bg=COLORS["tab_bar"],
            highlightbackground=COLORS["border_strong"],
            highlightcolor=COLORS["border_strong"],
            highlightthickness=1,
            padx=2,
            pady=2,
        )
        tab_bar.pack(fill="x", padx=12, pady=(2, 6))

        self.cat_buttons = []
        for idx, cat in enumerate(self.CATEGORIES):
            tab_bar.columnconfigure(idx, weight=1, uniform="icu_cat")
            btn = tk.Button(
                tab_bar,
                text=cat,
                font=(FONT_FAMILY, 9, "bold"),
                bd=0,
                relief="flat",
                cursor="hand2",
                pady=6,
                command=lambda i=idx: self._select_category_tab(i),
            )
            btn.grid(row=0, column=idx, sticky="nsew", padx=1)

            def on_enter(e, i=idx, b=btn):
                if i != self.cat_index:
                    b.configure(bg=COLORS["tab_inactive_hover"], fg=COLORS["tab_inactive_hover_fg"])

            def on_leave(e, i=idx, b=btn):
                if i != self.cat_index:
                    b.configure(bg=COLORS["tab_inactive_bg"], fg=COLORS["tab_inactive_fg"])

            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)
            self.cat_buttons.append(btn)
        self._refresh_category_tabs()

        # 2) 검색 · 약물 선택 · 체중 컴팩트 바
        self.ctrl_slot = tk.Frame(self, bg=COLORS["bg"])
        self.ctrl_slot.pack(fill="x", padx=12, pady=(0, 6))
        self.ctrl_outer = tk.Frame(
            self.ctrl_slot, bg=COLORS["card"],
            highlightbackground=COLORS["border"], highlightcolor=COLORS["border"],
            highlightthickness=1, padx=12, pady=8,
        )
        self.ctrl_outer.pack(fill="x")
        ctrl_card = self.ctrl_outer
        ctrl_row = tk.Frame(ctrl_card, bg=COLORS["card"])
        ctrl_row.pack(fill="x")

        tk.Label(ctrl_row, text="약물", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9, "bold")).pack(side="left", padx=(0, 6))
        self.drug_var = tk.StringVar()
        self.drug_cb = ttk.Combobox(
            ctrl_row, textvariable=self.drug_var, state="readonly",
            font=(FONT_FAMILY, 9), style="Clean.TCombobox", width=28,
        )
        self.drug_cb.pack(side="left", padx=(0, 12))
        self.drug_cb.bind("<<ComboboxSelected>>", self._on_drug_selected)

        tk.Label(ctrl_row, text="🔍", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 9)).pack(side="left", padx=(0, 4))
        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(ctrl_row, textvariable=self.search_var, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, 12))
        self.search_var.trace_add("write", lambda *args: self._on_search_change())

        tk.Label(ctrl_row, text="체중", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9, "bold")).pack(side="left", padx=(0, 4))
        self.weight_var = tk.StringVar(value="60")
        self.weight_entry = ttk.Entry(ctrl_row, textvariable=self.weight_var, width=6, font=(FONT_FAMILY, 9), style="Clean.TEntry", justify="center")
        self.weight_entry.pack(side="left")
        tk.Label(ctrl_row, text="kg", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 9)).pack(side="left", padx=(3, 0))
        self.weight_entry.bind("<KeyRelease>", lambda e: self.slots[self.active_slot].recalculate())
        self.weight_entry.bind("<Return>", lambda e: self.slots[self.active_slot].recalculate(show_error=True))

        # 3) 핑퐁 2-슬롯 뷰포트 (카테고리 Push Left/Right + 약물 Vertical Scroll Snap)
        self.viewport = tk.Frame(self, bg=COLORS["bg"])
        self.viewport.pack(expand=True, fill="both")
        self.slots = [ICUDrugPanel(self.viewport, self), ICUDrugPanel(self.viewport, self)]

        self._refresh_drug_combobox(load_mode=None)



    def prepare_entrance(self):
        panel = self.slots[self.active_slot]
        panel.left_card.place(x=0, y=22, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
        panel.right_card.place(x=0, y=26, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

    def play_entrance_animation(self):
        if not hasattr(self, "_entrance_holders"):
            self._entrance_holders = [[None], [None], [None]]
        for h in self._entrance_holders:
            if h[0] is not None:
                try:
                    self.after_cancel(h[0])
                except Exception:
                    pass
                h[0] = None

        # 1) 상단 컨트롤 카드 (0ms)
        try:
            self.update_idletasks()
            req_h = max(36, self.ctrl_outer.winfo_reqheight())
            self.ctrl_slot.configure(height=req_h)
            self.ctrl_slot.pack_propagate(False)
            self.ctrl_outer.pack_forget()
            self.ctrl_outer.place(x=0, y=14, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

            def _anim_ctrl(p):
                self.ctrl_outer.place(x=0, y=int(14 * (1.0 - p)), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

            def _done_ctrl():
                try:
                    self.ctrl_outer.place_forget()
                    self.ctrl_outer.pack(fill="x")
                    self.ctrl_slot.pack_propagate(True)
                except Exception:
                    pass

            run_smooth_anim(self, 0.19, _anim_ctrl, _done_ctrl, ease_out_cubic, self._entrance_holders[0])
        except Exception:
            pass

        # 2) 좌측 카드 (+45ms) & 3) 우측 카드 (+95ms)
        panel = self.slots[self.active_slot]
        panel.left_card.place(x=0, y=22, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
        panel.right_card.place(x=0, y=26, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

        def _start_left():
            run_smooth_anim(
                self, 0.22,
                lambda p: panel.left_card.place(x=0, y=int(22 * (1.0 - p)), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0),
                lambda: panel.left_card.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0),
                ease_out_cubic, self._entrance_holders[1],
            )

        def _start_right():
            run_smooth_anim(
                self, 0.23,
                lambda p: panel.right_card.place(x=0, y=int(26 * (1.0 - p)), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0),
                lambda: panel.right_card.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0),
                ease_out_cubic, self._entrance_holders[2],
            )

        self.after(45, _start_left)
        self.after(95, _start_right)

    def _refresh_category_tabs(self):
        for i, btn in enumerate(self.cat_buttons):
            if i == self.cat_index:
                btn.configure(
                    bg=COLORS["primary"], fg="#FFFFFF",
                    activebackground=COLORS["primary_hover"], activeforeground="#FFFFFF",
                )
            else:
                btn.configure(
                    bg=COLORS["tab_bar"], fg=COLORS["text_muted"],
                    activebackground=COLORS["tab_hover"], activeforeground=COLORS["text"],
                )

    def _select_category_tab(self, new_idx):
        if new_idx == self.cat_index:
            return
        direction = 1 if new_idx > self.cat_index else -1
        self.cat_index = new_idx
        self._refresh_category_tabs()
        self._apply_filter()
        self._refresh_drug_combobox(load_mode=("horizontal", direction))

    def _on_search_change(self):
        self._apply_filter()
        self._refresh_drug_combobox(load_mode=("vertical", 1))

    def _apply_filter(self):
        cat = self.CATEGORIES[self.cat_index]
        q = self.search_var.get().strip().lower()
        res = []
        for d in self.drugs:
            if cat != "전체" and d["category"] != cat:
                continue
            if q and (q not in d["name"].lower() and q not in d["eng"].lower()):
                continue
            res.append(d)
        self.filtered_drugs = res

    def _refresh_drug_combobox(self, load_mode=None):
        labels = [f"{d['name']} ({d.get('display_eng', d['eng'].split(' ')[0])})" for d in self.filtered_drugs]
        self.drug_cb["values"] = labels
        if not labels:
            self.drug_var.set("검색 결과 없음")
            return

        if self.current_drug in self.filtered_drugs and load_mode is None:
            idx = self.filtered_drugs.index(self.current_drug)
            self.drug_cb.current(idx)
            return

        if self.current_drug in self.filtered_drugs and load_mode and load_mode[0] == "vertical":
            idx = self.filtered_drugs.index(self.current_drug)
            self.drug_cb.current(idx)
            return

        self.drug_cb.current(0)
        target_drug = self.filtered_drugs[0]
        if load_mode is None:
            self.current_drug = target_drug
        else:
            axis, direction = load_mode
            self._transition_to_drug(target_drug, axis=axis, direction=direction)

    def _on_drug_selected(self, event=None):
        idx = self.drug_cb.current()
        if 0 <= idx < len(self.filtered_drugs):
            new_drug = self.filtered_drugs[idx]
            if new_drug is self.current_drug:
                return
            old_idx = self.drugs.index(self.current_drug) if self.current_drug in self.drugs else 0
            new_global_idx = self.drugs.index(new_drug) if new_drug in self.drugs else 0
            direction = 1 if new_global_idx >= old_idx else -1
            self._transition_to_drug(new_drug, axis="vertical", direction=direction)

    def _transition_to_drug(self, new_drug, axis="vertical", direction=1):
        """axis='horizontal' -> Push Left/Right, axis='vertical' -> Scroll Snap"""
        if self._anim_holder[0] is not None:
            try:
                self.app.root.after_cancel(self._anim_holder[0])
            except Exception:
                pass
            self._anim_holder[0] = None
            if self._anim_outgoing is not None:
                self._anim_outgoing.place_forget()
                self._anim_outgoing = None
            self.slots[self.active_slot].place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

        old_slot = self.active_slot
        new_slot = 1 - self.active_slot
        self.active_slot = new_slot
        self.current_drug = new_drug

        old_panel = self.slots[old_slot]
        new_panel = self.slots[new_slot]
        new_panel.load_drug(new_drug)

        self._anim_outgoing = old_panel
        vw = self.viewport.winfo_width()
        vh = self.viewport.winfo_height()
        use_px = vw > 20 and vh > 20

        if axis == "horizontal":
            if use_px:
                new_panel.place(x=direction * vw, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
            else:
                new_panel.place(relx=float(direction), rely=0.0, relwidth=1.0, relheight=1.0)
        else:
            if use_px:
                new_panel.place(x=0, y=direction * vh, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
            else:
                new_panel.place(relx=0.0, rely=float(direction), relwidth=1.0, relheight=1.0)
        new_panel.lift()
        self.viewport.update_idletasks()

        easing = ease_in_out_cubic if axis == "horizontal" else ease_out_cubic
        duration = 0.22 if axis == "horizontal" else 0.21

        def on_frame(p):
            if axis == "horizontal":
                if use_px:
                    old_panel.place(x=int(-direction * vw * p), y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
                    new_panel.place(x=int(direction * vw * (1.0 - p)), y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
                else:
                    old_panel.place(relx=-direction * p, rely=0.0, relwidth=1.0, relheight=1.0)
                    new_panel.place(relx=direction * (1.0 - p), rely=0.0, relwidth=1.0, relheight=1.0)
            else:
                if use_px:
                    old_panel.place(x=0, y=int(-direction * vh * p), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
                    new_panel.place(x=0, y=int(direction * vh * (1.0 - p)), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
                else:
                    old_panel.place(relx=0.0, rely=-direction * p, relwidth=1.0, relheight=1.0)
                    new_panel.place(relx=0.0, rely=direction * (1.0 - p), relwidth=1.0, relheight=1.0)

        def on_done():
            old_panel.place_forget()
            new_panel.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
            self._anim_outgoing = None

        run_smooth_anim(self.app.root, duration, on_frame, on_done, easing, self._anim_holder)





# ==============================================================================
# 주사제 희석 · 실전 처방 계산기 패널 (체중·CrCl·적응증 기반 자동 산출)
# ==============================================================================
class DilutionDrugPanel(tk.Frame):
    def __init__(self, parent, dil_view):
        super().__init__(parent, bg=COLORS["bg"])
        self.dil = dil_view
        self.app = dil_view.app
        self.drug = None
        self._copy_text = ""
        self.restrict_var = tk.BooleanVar(value=False)
        self._build_ui()

    def _build_ui(self):
        grid_host = tk.Frame(self, bg=COLORS["bg"])
        grid_host.pack(expand=True, fill="both", padx=12, pady=(2, 10))
        grid_host.columnconfigure(0, weight=10, uniform="dil_col")
        grid_host.columnconfigure(1, weight=11, uniform="dil_col")
        grid_host.rowconfigure(0, weight=1)

        # ---------------- 좌측 컬럼: 약물 정보 + 적응증/옵션 + 주의사항 ----------------
        left_slot = tk.Frame(grid_host, bg=COLORS["bg"])
        left_slot.grid(row=0, column=0, sticky="nsew", padx=(0, 5))
        left_card = tk.Frame(
            left_slot, bg=COLORS["card"],
            highlightbackground=COLORS["border"], highlightcolor=COLORS["border"],
            highlightthickness=1, padx=14, pady=12,
        )
        left_card.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
        self.left_card = left_card

        hdr = tk.Frame(left_card, bg=COLORS["card"])
        hdr.pack(fill="x")
        self.lbl_name = tk.Label(hdr, text="", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 11, "bold"))
        self.lbl_name.pack(side="left")
        self.lbl_cat = tk.Label(
            hdr, text="", bg=COLORS["primary_soft"], fg=COLORS["primary"],
            font=(FONT_FAMILY, 8, "bold"), padx=6, pady=1,
        )
        self.lbl_cat.pack(side="right")

        self.lbl_eng = tk.Label(left_card, text="", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8), anchor="w")
        self.lbl_eng.pack(fill="x", pady=(2, 8))

        # 권장 수액 강조 바
        self.diluent_bar = tk.Frame(
            left_card, bg=COLORS["primary_soft"],
            highlightbackground=COLORS["primary_border"], highlightcolor=COLORS["primary_border"],
            highlightthickness=1, padx=10, pady=6,
        )
        self.diluent_bar.pack(fill="x", pady=(0, 10))
        self.lbl_diluent_cap = tk.Label(self.diluent_bar, text="권장 수액 (Usual Diluent)", bg=COLORS["primary_soft"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8, "bold"))
        self.lbl_diluent_cap.pack(anchor="w")
        self.lbl_diluent = tk.Label(self.diluent_bar, text="", bg=COLORS["primary_soft"], fg=COLORS["primary"], font=(FONT_FAMILY, 10, "bold"), anchor="w", justify="left", wraplength=290)
        self.lbl_diluent.pack(fill="x", pady=(2, 0))

        # 적응증 / 용법 선택
        tk.Label(left_card, text="적응증 · 용법 선택", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9, "bold")).pack(anchor="w", pady=(0, 4))
        self.sc_var = tk.StringVar()
        self.sc_cb = ttk.Combobox(left_card, textvariable=self.sc_var, state="readonly", font=(FONT_FAMILY, 9), style="Clean.TCombobox")
        self.sc_cb.pack(fill="x", pady=(0, 6))
        self.sc_cb.bind("<<ComboboxSelected>>", lambda e: self.recalculate())

        # 수액 제한 옵션 체크박스 (TMP-SMX / Vancomycin 등 해당 약물에서만 표시)
        self.chk_restrict = ttk.Checkbutton(
            left_card,
            text="수액 제한 프로토콜 적용 (최소 희석 부피)",
            variable=self.restrict_var,
            command=self.recalculate,
            style="Card.TRadiobutton",
        )
        self.chk_restrict.pack(anchor="w", pady=(2, 8))

        # 핵심 주의사항 박스
        caution_box = tk.Frame(
            left_card, bg=COLORS["warning_soft"],
            highlightbackground="#FDE68A", highlightcolor="#FDE68A",
            highlightthickness=1, padx=10, pady=8,
        )
        caution_box.pack(side="bottom", fill="x")
        tk.Label(caution_box, text="⚠ 핵심 주의사항", bg=COLORS["warning_soft"], fg=COLORS["warning"], font=(FONT_FAMILY, 8, "bold")).pack(anchor="w")
        self.lbl_caution = tk.Label(
            caution_box, text="", bg=COLORS["warning_soft"], fg="#92400E",
            font=(FONT_FAMILY, 8), anchor="w", justify="left", wraplength=290,
        )
        self.lbl_caution.pack(fill="x", pady=(2, 0))

        # ---------------- 우측 컬럼: 자동 계산된 실전 처방 오더 ----------------
        right_slot = tk.Frame(grid_host, bg=COLORS["bg"])
        right_slot.grid(row=0, column=1, sticky="nsew", padx=(5, 0))
        right_box = tk.Frame(
            right_slot, bg=COLORS["primary_soft"],
            highlightbackground=COLORS["primary_border"], highlightcolor=COLORS["primary_border"],
            highlightthickness=1, padx=12, pady=10,
        )
        right_box.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
        self.right_card = right_box

        r_top = tk.Frame(right_box, bg=COLORS["primary_soft"])
        r_top.pack(fill="x", pady=(0, 8))
        self.lbl_renal_badge = tk.Label(
            r_top, text="표준 용량", bg=COLORS["success_soft"], fg=COLORS["success"],
            font=(FONT_FAMILY, 8, "bold"), padx=7, pady=2, wraplength=245, justify="left",
        )
        self.lbl_renal_badge.pack(side="left")

        self.btn_copy = self.app.create_button(r_top, "📋 오더 복사", self._copy_order, "ghost", padx=8, pady=2)
        self.btn_copy.configure(font=(FONT_FAMILY, 8, "bold"))
        self.btn_copy.pack(side="right")

        # 3개 핵심 결과 카드 (1회 용량 & 간격 / 희석 수액 / 주입 시간 & 속도)
        c1 = tk.Frame(right_box, bg=COLORS["card"], highlightbackground=COLORS["primary_border"], highlightthickness=1, padx=10, pady=7)
        c1.pack(fill="x", pady=(0, 6))
        tk.Label(c1, text="1회 권장 용량 · 투여 간격", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8, "bold")).pack(anchor="w")
        self.lbl_res_dose = tk.Label(c1, text="-", bg=COLORS["card"], fg=COLORS["primary"], font=(FONT_FAMILY, 12, "bold"), anchor="w")
        self.lbl_res_dose.pack(fill="x", pady=(2, 0))
        self.lbl_res_interval = tk.Label(c1, text="", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9, "bold"), anchor="w")
        self.lbl_res_interval.pack(fill="x")

        c2 = tk.Frame(right_box, bg=COLORS["card"], highlightbackground=COLORS["primary_border"], highlightthickness=1, padx=10, pady=7)
        c2.pack(fill="x", pady=(0, 6))
        tk.Label(c2, text="표준 희석 수액 · 최종 부피", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8, "bold")).pack(anchor="w")
        self.lbl_res_fluid = tk.Label(c2, text="-", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 10, "bold"), anchor="w", justify="left", wraplength=315)
        self.lbl_res_fluid.pack(fill="x", pady=(2, 0))

        c3 = tk.Frame(right_box, bg=COLORS["card"], highlightbackground=COLORS["primary_border"], highlightthickness=1, padx=10, pady=7)
        c3.pack(fill="x", pady=(0, 6))
        tk.Label(c3, text="권장 주입 시간 · 펌프 속도", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8, "bold")).pack(anchor="w")
        self.lbl_res_rate = tk.Label(c3, text="-", bg=COLORS["card"], fg=COLORS["primary"], font=(FONT_FAMILY, 10, "bold"), anchor="w")
        self.lbl_res_rate.pack(fill="x", pady=(2, 0))

        self.lbl_detail_note = tk.Label(
            right_box, text="", bg=COLORS["primary_soft"], fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 8), anchor="w", justify="left", wraplength=325,
        )
        self.lbl_detail_note.pack(fill="x", pady=(0, 6))

        # EMR 오더 미리보기
        self.lbl_order = tk.Label(
            right_box, text="", bg="#FFFFFF", fg=COLORS["text"],
            font=(FONT_FAMILY, 8), anchor="w", justify="left", wraplength=320,
            padx=9, pady=6, highlightbackground=COLORS["border"], highlightthickness=1,
        )
        self.lbl_order.pack(side="bottom", fill="x")

    def load_drug(self, drug):
        self.drug = drug
        self.lbl_name.configure(text=drug["name"])
        self.lbl_cat.configure(text=drug["category"])
        self.lbl_eng.configure(text=f"{drug['eng']}  ·  {drug['brand']}")
        self.lbl_caution.configure(text=drug["caution"])

        warn = drug.get("diluent_warn", False)
        bg_d = COLORS["danger_soft"] if warn else COLORS["primary_soft"]
        bd_d = "#FECACA" if warn else COLORS["primary_border"]
        fg_d = COLORS["danger"] if warn else COLORS["primary"]
        self.diluent_bar.configure(bg=bg_d, highlightbackground=bd_d, highlightcolor=bd_d)
        self.lbl_diluent_cap.configure(bg=bg_d)
        self.lbl_diluent.configure(text=drug["diluent"], bg=bg_d, fg=fg_d)

        sc_labels = [s["label"] for s in drug["scenarios"]]
        self.sc_cb["values"] = sc_labels
        self.sc_cb.current(0)

        self.restrict_var.set(False)
        if drug.get("has_restrict", False):
            self.chk_restrict.pack(anchor="w", pady=(2, 8))
        else:
            self.chk_restrict.pack_forget()

        self.recalculate()

    def recalculate(self):
        if not self.drug:
            return
        try:
            weight_kg = float((self.dil.weight_var.get().strip() or "60").replace(",", ""))
            crcl = float((self.dil.crcl_var.get().strip() or "80").replace(",", ""))
            if weight_kg <= 0:
                weight_kg = 60.0
            if crcl < 0:
                crcl = 0.0
        except ValueError:
            self.lbl_res_dose.configure(text="체중/CrCl 입력 확인")
            return

        sc_idx = max(0, self.sc_cb.current())
        res = compute_dilution_order(self.drug, sc_idx, weight_kg, crcl, self.restrict_var.get())

        badge_txt, badge_kind = res["renal_badge"]
        if badge_kind == "danger":
            self.lbl_renal_badge.configure(text=badge_txt, bg=COLORS["danger_soft"], fg=COLORS["danger"])
        elif badge_kind == "warn":
            self.lbl_renal_badge.configure(text=badge_txt, bg=COLORS["warning_soft"], fg=COLORS["warning"])
        else:
            self.lbl_renal_badge.configure(text=badge_txt, bg=COLORS["success_soft"], fg=COLORS["success"])

        self.lbl_res_dose.configure(text=res["dose_str"])
        self.lbl_res_interval.configure(text=res["interval_str"])
        self.lbl_res_fluid.configure(text=res["fluid_str"])
        self.lbl_res_rate.configure(text=res["rate_str"])
        self.lbl_detail_note.configure(text=res["detail_note"])
        self._copy_text = res["order_text"]
        self.lbl_order.configure(text=res["order_text"])

    def _copy_order(self):
        if not self._copy_text:
            return
        self.app.root.clipboard_clear()
        self.app.root.clipboard_append(self._copy_text)
        self.app.root.update()
        self.btn_copy.configure(text="복사됨 ✓", fg=COLORS["success"])
        self.app.root.after(1200, lambda: self.app._safe_btn_text(self.btn_copy, "📋 오더 복사", COLORS["primary"]))


class IVDilutionView(tk.Frame):
    CATEGORIES = ["전체", "항생제", "항바이러스·진균", "철분·전해질·영양", "신경·진통·기타"]

    def __init__(self, parent, app):
        super().__init__(parent, bg=COLORS["bg"])
        self.app = app
        self.drugs = sorted(DEFAULT_DILUTION_DRUGS, key=lambda d: d["name"])
        self.filtered_drugs = list(self.drugs)
        self.current_drug = self.drugs[0]
        self.cat_index = 0
        self.active_slot = 0
        self._anim_holder = [None]
        self._anim_outgoing = None

        self._build_ui()
        self.slots[0].load_drug(self.current_drug)
        self.slots[0].place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

    def _build_ui(self):
        # 1) 상단 카테고리 탭 바 (Push Left / Right)
        tab_bar = tk.Frame(
            self, bg=COLORS["tab_bar"],
            highlightbackground=COLORS["border_strong"], highlightcolor=COLORS["border_strong"],
            highlightthickness=1, padx=2, pady=2,
        )
        tab_bar.pack(fill="x", padx=12, pady=(2, 6))

        self.cat_buttons = []
        for idx, cat in enumerate(self.CATEGORIES):
            tab_bar.columnconfigure(idx, weight=1, uniform="dil_cat")
            btn = tk.Button(
                tab_bar, text=cat, font=(FONT_FAMILY, 8, "bold"),
                bd=0, relief="flat", cursor="hand2", pady=6,
                command=lambda i=idx: self._select_category_tab(i),
            )
            btn.grid(row=0, column=idx, sticky="nsew", padx=1)

            def on_enter(e, i=idx, b=btn):
                if i != self.cat_index:
                    b.configure(bg=COLORS["tab_inactive_hover"], fg=COLORS["tab_inactive_hover_fg"])

            def on_leave(e, i=idx, b=btn):
                if i != self.cat_index:
                    b.configure(bg=COLORS["tab_inactive_bg"], fg=COLORS["tab_inactive_fg"])

            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)
            self.cat_buttons.append(btn)
        self._refresh_category_tabs()

        # 2) 약물 선택 + 검색 + 환자 체중/신기능(CrCl) 공통 입력 바
        self.ctrl_slot = tk.Frame(self, bg=COLORS["bg"])
        self.ctrl_slot.pack(fill="x", padx=12, pady=(0, 6))
        self.ctrl_outer = tk.Frame(
            self.ctrl_slot, bg=COLORS["card"],
            highlightbackground=COLORS["border"], highlightcolor=COLORS["border"],
            highlightthickness=1, padx=12, pady=8,
        )
        self.ctrl_outer.pack(fill="x")
        ctrl_card = self.ctrl_outer
        row = tk.Frame(ctrl_card, bg=COLORS["card"])
        row.pack(fill="x")

        tk.Label(row, text="약물", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9, "bold")).pack(side="left", padx=(0, 5))
        self.drug_var = tk.StringVar()
        self.drug_cb = ttk.Combobox(
            row, textvariable=self.drug_var, state="readonly",
            font=(FONT_FAMILY, 9), style="Clean.TCombobox", width=24,
        )
        self.drug_cb.pack(side="left", padx=(0, 8))
        self.drug_cb.bind("<<ComboboxSelected>>", self._on_drug_selected)

        tk.Label(row, text="🔍", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 9)).pack(side="left", padx=(0, 3))
        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(row, textvariable=self.search_var, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.search_var.trace_add("write", lambda *args: self._on_search_change())

        tk.Label(row, text="체중", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 8, "bold")).pack(side="left", padx=(0, 3))
        self.weight_var = tk.StringVar(value="60")
        w_ent = ttk.Entry(row, textvariable=self.weight_var, width=5, font=(FONT_FAMILY, 9), style="Clean.TEntry", justify="center")
        w_ent.pack(side="left")
        tk.Label(row, text="kg", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8)).pack(side="left", padx=(2, 8))

        tk.Label(row, text="CrCl", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 8, "bold")).pack(side="left", padx=(0, 3))
        self.crcl_var = tk.StringVar(value="80")
        c_ent = ttk.Entry(row, textvariable=self.crcl_var, width=5, font=(FONT_FAMILY, 9), style="Clean.TEntry", justify="center")
        c_ent.pack(side="left")
        tk.Label(row, text="mL/min", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8)).pack(side="left", padx=(2, 0))

        for ent in (w_ent, c_ent):
            ent.bind("<KeyRelease>", lambda e: self.slots[self.active_slot].recalculate())
            ent.bind("<Return>", lambda e: self.slots[self.active_slot].recalculate())

        # 3) 핑퐁 2-슬롯 뷰포트
        self.viewport = tk.Frame(self, bg=COLORS["bg"])
        self.viewport.pack(expand=True, fill="both")
        self.slots = [DilutionDrugPanel(self.viewport, self), DilutionDrugPanel(self.viewport, self)]

        self._refresh_drug_combobox(load_mode=None)

    def prepare_entrance(self):
        panel = self.slots[self.active_slot]
        panel.left_card.place(x=0, y=22, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
        panel.right_card.place(x=0, y=26, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

    def play_entrance_animation(self):
        if not hasattr(self, "_entrance_holders"):
            self._entrance_holders = [[None], [None], [None]]
        for h in self._entrance_holders:
            if h[0] is not None:
                try:
                    self.after_cancel(h[0])
                except Exception:
                    pass
                h[0] = None

        # 1) 상단 컨트롤 카드 (0ms)
        try:
            self.update_idletasks()
            req_h = max(36, self.ctrl_outer.winfo_reqheight())
            self.ctrl_slot.configure(height=req_h)
            self.ctrl_slot.pack_propagate(False)
            self.ctrl_outer.pack_forget()
            self.ctrl_outer.place(x=0, y=14, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

            def _anim_ctrl(p):
                self.ctrl_outer.place(x=0, y=int(14 * (1.0 - p)), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

            def _done_ctrl():
                try:
                    self.ctrl_outer.place_forget()
                    self.ctrl_outer.pack(fill="x")
                    self.ctrl_slot.pack_propagate(True)
                except Exception:
                    pass

            run_smooth_anim(self, 0.19, _anim_ctrl, _done_ctrl, ease_out_cubic, self._entrance_holders[0])
        except Exception:
            pass

        # 2) 좌측 카드 (+45ms) & 3) 우측 카드 (+95ms)
        panel = self.slots[self.active_slot]
        panel.left_card.place(x=0, y=22, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
        panel.right_card.place(x=0, y=26, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

        def _start_left():
            run_smooth_anim(
                self, 0.22,
                lambda p: panel.left_card.place(x=0, y=int(22 * (1.0 - p)), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0),
                lambda: panel.left_card.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0),
                ease_out_cubic, self._entrance_holders[1],
            )

        def _start_right():
            run_smooth_anim(
                self, 0.23,
                lambda p: panel.right_card.place(x=0, y=int(26 * (1.0 - p)), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0),
                lambda: panel.right_card.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0),
                ease_out_cubic, self._entrance_holders[2],
            )

        self.after(45, _start_left)
        self.after(95, _start_right)

    def _refresh_category_tabs(self):
        for i, btn in enumerate(self.cat_buttons):
            if i == self.cat_index:
                btn.configure(
                    bg=COLORS["tab_active_bg"], fg=COLORS["tab_active_fg"],
                    activebackground=COLORS["tab_active_hover"], activeforeground=COLORS["tab_active_fg"],
                )
            else:
                btn.configure(
                    bg=COLORS["tab_inactive_bg"], fg=COLORS["tab_inactive_fg"],
                    activebackground=COLORS["tab_inactive_hover"], activeforeground=COLORS["tab_inactive_hover_fg"],
                )

    def _select_category_tab(self, new_idx):
        if new_idx == self.cat_index:
            return
        direction = 1 if new_idx > self.cat_index else -1
        self.cat_index = new_idx
        self._refresh_category_tabs()
        self._apply_filter()
        self._refresh_drug_combobox(load_mode=("horizontal", direction))

    def _on_search_change(self):
        self._apply_filter()
        self._refresh_drug_combobox(load_mode=("vertical", 1))

    def _apply_filter(self):
        cat = self.CATEGORIES[self.cat_index]
        q = self.search_var.get().strip().lower()
        res = []
        for d in self.drugs:
            if cat != "전체" and d["category"] != cat:
                continue
            if q and (q not in d["name"].lower() and q not in d["eng"].lower() and q not in d["brand"].lower()):
                continue
            res.append(d)
        self.filtered_drugs = res

    def _refresh_drug_combobox(self, load_mode=None):
        labels = [f"{d['name']} ({d['brand']})" for d in self.filtered_drugs]
        self.drug_cb["values"] = labels
        if not labels:
            self.drug_var.set("검색 결과 없음")
            return
        if self.current_drug in self.filtered_drugs and (load_mode is None or load_mode[0] == "vertical"):
            self.drug_cb.current(self.filtered_drugs.index(self.current_drug))
            return
        self.drug_cb.current(0)
        target = self.filtered_drugs[0]
        if load_mode is None:
            self.current_drug = target
        else:
            axis, direction = load_mode
            self._transition_to_drug(target, axis=axis, direction=direction)

    def _on_drug_selected(self, event=None):
        idx = self.drug_cb.current()
        if 0 <= idx < len(self.filtered_drugs):
            new_drug = self.filtered_drugs[idx]
            if new_drug is self.current_drug:
                return
            old_idx = self.drugs.index(self.current_drug) if self.current_drug in self.drugs else 0
            new_global_idx = self.drugs.index(new_drug) if new_drug in self.drugs else 0
            direction = 1 if new_global_idx >= old_idx else -1
            self._transition_to_drug(new_drug, axis="vertical", direction=direction)

    def _transition_to_drug(self, new_drug, axis="vertical", direction=1):
        if self._anim_holder[0] is not None:
            try:
                self.app.root.after_cancel(self._anim_holder[0])
            except Exception:
                pass
            self._anim_holder[0] = None
            if self._anim_outgoing is not None:
                self._anim_outgoing.place_forget()
                self._anim_outgoing = None
            self.slots[self.active_slot].place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

        old_slot = self.active_slot
        new_slot = 1 - self.active_slot
        self.active_slot = new_slot
        self.current_drug = new_drug

        old_panel = self.slots[old_slot]
        new_panel = self.slots[new_slot]
        new_panel.load_drug(new_drug)

        self._anim_outgoing = old_panel
        vw = self.viewport.winfo_width()
        vh = self.viewport.winfo_height()
        use_px = vw > 20 and vh > 20

        if axis == "horizontal":
            if use_px:
                new_panel.place(x=direction * vw, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
            else:
                new_panel.place(relx=float(direction), rely=0.0, relwidth=1.0, relheight=1.0)
        else:
            if use_px:
                new_panel.place(x=0, y=direction * vh, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
            else:
                new_panel.place(relx=0.0, rely=float(direction), relwidth=1.0, relheight=1.0)
        new_panel.lift()
        self.viewport.update_idletasks()

        easing = ease_in_out_cubic if axis == "horizontal" else ease_out_cubic
        duration = 0.22 if axis == "horizontal" else 0.21

        def on_frame(p):
            if axis == "horizontal":
                if use_px:
                    old_panel.place(x=int(-direction * vw * p), y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
                    new_panel.place(x=int(direction * vw * (1.0 - p)), y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
                else:
                    old_panel.place(relx=-direction * p, rely=0.0, relwidth=1.0, relheight=1.0)
                    new_panel.place(relx=direction * (1.0 - p), rely=0.0, relwidth=1.0, relheight=1.0)
            else:
                if use_px:
                    old_panel.place(x=0, y=int(-direction * vh * p), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
                    new_panel.place(x=0, y=int(direction * vh * (1.0 - p)), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
                else:
                    old_panel.place(relx=0.0, rely=-direction * p, relwidth=1.0, relheight=1.0)
                    new_panel.place(relx=0.0, rely=direction * (1.0 - p), relwidth=1.0, relheight=1.0)

        def on_done():
            old_panel.place_forget()
            new_panel.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
            self._anim_outgoing = None

        run_smooth_anim(self.app.root, duration, on_frame, on_done, easing, self._anim_holder)


# ==============================================================================
# 메인 앱: DrSongCalc (Windows 10 스타일 햄버거 메뉴 + 스켈레톤 리사이즈 전환)
# ==============================================================================
class DateCalculatorApp:
    BASIC_SIZE = (390, 515)
    ICU_SIZE = (740, 545)
    DILUTION_SIZE = (720, 535)

    def __init__(self, root):
        self.root = root
        self.root.withdraw()
        self.root.title("DrSongCalc")
        self.root.configure(bg=COLORS["bg"])

        try:
            myappid = "drsong.calc.version_4"
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
        except Exception:
            pass
        try:
            self.root.iconbitmap(resource_path("favicon.ico"))
        except Exception:
            pass

        self.root.minsize(375, 480)

        # 저장된 사용자 테마 및 창 투명도 불러오기
        saved_settings = load_user_settings()
        saved_theme = saved_settings.get("theme", DEFAULT_THEME_KEY)
        if saved_theme not in THEMES:
            saved_theme = DEFAULT_THEME_KEY
        self.current_theme = saved_theme
        try:
            saved_alpha = float(saved_settings.get("alpha", 1.0))
        except Exception:
            saved_alpha = 1.0
        self.user_alpha = max(0.55, min(1.0, saved_alpha))
        COLORS.clear()
        COLORS.update(THEMES[self.current_theme]["colors"])

        self.current_mode = "basic"
        self.drawer_open = False
        self._drawer_holder = [None]
        self._resize_holder = [None]
        self._skel_exit_holder = [None]
        self._fade_holder = [None]
        self._theme_switching = False
        self._skeleton = None
        self.topmost_var = tk.BooleanVar(value=False)

        self.unit_factors = {
            "weight": {"kg": 1.0, "lbs": 0.453592},
            "cr": {"mg/dL": 1.0, "umol/L": 1.0 / 88.4},
            "height": {"cm": 1.0, "m": 100.0, "in": 2.54},
            "na": {"mEq/L": 1.0, "mmol/L": 1.0},
            "k": {"mEq/L": 1.0, "mmol/L": 1.0},
            "osm": {"mOsm/kg": 1.0, "mmol/kg": 1.0},
        }
        self.copy_texts = {}

        self._saved_win_pos = None
        if isinstance(saved_settings.get("win_x"), (int, float)) and isinstance(saved_settings.get("win_y"), (int, float)):
            self._saved_win_pos = (int(saved_settings["win_x"]), int(saved_settings["win_y"]))

        self._launch_holder = [None]
        self._build_main_ui(restore_mode="basic", restore_tab=0, apply_alpha=False)

        self.root.bind("<Key>", self.handle_keypress)
        self.root.bind("<Button-1>", self._on_root_click, add="+")
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

        self._play_launch_animation()

    def _compute_initial_position(self, w, h):
        """마지막 닫은 위치(멀티모니터 유효 범위 내) 또는 주 모니터 정중앙 좌표를 반환합니다."""
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        default_x = max(10, (sw - w) // 2)
        default_y = max(10, (sh - h) // 2)

        if self._saved_win_pos is None:
            return default_x, default_y

        sx, sy = self._saved_win_pos
        try:
            user32 = ctypes.windll.user32
            vx = user32.GetSystemMetrics(76)
            vy = user32.GetSystemMetrics(77)
            vw = user32.GetSystemMetrics(78)
            vh = user32.GetSystemMetrics(79)
            if vw > 0 and vh > 0:
                if vx - 20 <= sx <= vx + vw - 120 and vy - 10 <= sy <= vy + vh - 120:
                    return max(vx + 5, min(sx, vx + vw - w - 5)), max(vy + 5, min(sy, vy + vh - h - 35))
                return default_x, default_y
        except Exception:
            pass

        if 0 <= sx <= sw - 120 and 0 <= sy <= sh - 120:
            return sx, sy
        return default_x, default_y

    def _draw_launch_emblem(self, canvas, cx, cy, scale, bg_color, fg_color, show_title=True):
        """트위터 iOS 스타일 벡터 엠블럼(의료 십자 + 계산기 배지)을 주어진 배율로 그립니다."""
        canvas.delete("emblem")
        r = 34.0 * scale
        # 둥근 배지 배경 (8각형 근사 + 원형 코너로 매끄러운 스쿼클 느낌)
        cr = r * 0.38
        x0, y0, x1, y1 = cx - r, cy - r, cx + r, cy + r
        canvas.create_oval(x0, y0, x0 + 2 * cr, y0 + 2 * cr, fill=fg_color, outline="", tags="emblem")
        canvas.create_oval(x1 - 2 * cr, y0, x1, y0 + 2 * cr, fill=fg_color, outline="", tags="emblem")
        canvas.create_oval(x0, y1 - 2 * cr, x0 + 2 * cr, y1, fill=fg_color, outline="", tags="emblem")
        canvas.create_oval(x1 - 2 * cr, y1 - 2 * cr, x1, y1, fill=fg_color, outline="", tags="emblem")
        canvas.create_rectangle(x0 + cr, y0, x1 - cr, y1, fill=fg_color, outline="", tags="emblem")
        canvas.create_rectangle(x0, y0 + cr, x1, y1 - cr, fill=fg_color, outline="", tags="emblem")

        # 중앙 의료 십자(+) 컷아웃
        arm = 16.5 * scale
        thick = 5.5 * scale
        canvas.create_rectangle(cx - thick, cy - arm, cx + thick, cy + arm, fill=bg_color, outline="", tags="emblem")
        canvas.create_rectangle(cx - arm, cy - thick, cx + arm, cy + thick, fill=bg_color, outline="", tags="emblem")

        if show_title and scale < 1.35:
            fsize = max(8, int(round(11 * scale)))
            canvas.create_text(
                cx, cy + r + 20 * scale,
                text="DrSongCalc",
                fill=fg_color,
                font=(FONT_FAMILY, fsize, "bold"),
                tags="emblem",
            )

    def _play_launch_animation(self):
        """iOS 트위터 런치 스타일: 풀사이즈 페이드인 -> 엠블럼 살짝 수축 -> 폭발적 확대 전환."""
        tw, th = self.BASIC_SIZE
        tx, ty = self._compute_initial_position(tw, th)
        target_alpha = self.user_alpha

        # 창 자체는 처음부터 정확한 최종 크기·위치로 고정 (Win32 리사이즈 떨림 제거)
        self.root.geometry(f"{tw}x{th}+{tx}+{ty}")
        try:
            self.root.attributes("-alpha", 0.0)
        except Exception:
            pass

        # 현재 테마 대표 색상의 풀스크린 런치 캔버스 오버레이
        splash_bg = COLORS["primary"]
        splash_fg = "#FFFFFF"
        splash = tk.Canvas(self.root, bg=splash_bg, highlightthickness=0, bd=0)
        splash.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
        tk.Widget.lift(splash)

        cx, cy = tw / 2.0, th / 2.0 - 10.0
        self._draw_launch_emblem(splash, cx, cy, 1.0, splash_bg, splash_fg, show_title=True)

        # 다른 창 뒤에 숨지 않도록 순간 최상위 + 포커스 확보
        self.root.deiconify()
        try:
            self.root.attributes("-topmost", True)
        except Exception:
            pass
        self.root.lift()
        try:
            self.root.focus_force()
        except Exception:
            self.root.focus_set()

        # Phase 1 (0.22s): 창 전체 부드럽게 Fade-in
        def _phase1_frame(p):
            try:
                self.root.attributes("-alpha", target_alpha * p)
            except Exception:
                pass

        # Phase 1.5 (0.18s hold) -> Phase 2 (0.26s): 엠블럼 인식 후 살짝 수축 (1.0 -> 0.74, 탄성 예비동작)
        def _phase1_done():
            try:
                self.root.attributes("-alpha", target_alpha)
                self.root.attributes("-topmost", bool(self.topmost_var.get()))
            except Exception:
                pass
            if splash.winfo_exists():
                self.root.after(180, _phase2_start)

        def _phase2_start():
            if not splash.winfo_exists():
                return

            def _p2_frame(p):
                if not splash.winfo_exists():
                    return
                sc = 1.0 - 0.26 * p
                self._draw_launch_emblem(splash, cx, cy, sc, splash_bg, splash_fg, show_title=True)

            run_smooth_anim(self.root, 0.26, _p2_frame, _phase3_start, ease_in_out_cubic, self._launch_holder)

        # Phase 3 (0.42s): 엠블럼이 화면 밖으로 폭발적으로 확대(0.74 -> 12.0x)되며 본체 UI 공개!
        def _phase3_start():
            if not splash.winfo_exists():
                return

            def _p3_frame(p):
                if not splash.winfo_exists():
                    return
                # ease-in 가속 곡선(p^3)으로 트위터 특유의 시원한 폭발 확대감 구현
                ep = p * p * p
                sc = 0.74 + 11.26 * ep
                self._draw_launch_emblem(splash, cx, cy, sc, splash_bg, splash_fg, show_title=False)
                # 확대가 화면을 덮는 후반부(p > 0.70)에 캔버스 자체가 깔끔하게 걷히며 계산기 등장
                if p > 0.70:
                    wipe_p = (p - 0.70) / 0.30
                    splash.place(x=0, y=-int(th * wipe_p * wipe_p), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

            def _p3_done():
                try:
                    if splash.winfo_exists():
                        splash.destroy()
                except Exception:
                    pass
                self.root.lift()
                self.root.focus_set()

            run_smooth_anim(self.root, 0.42, _p3_frame, _p3_done, lambda t: t, self._launch_holder)

        run_smooth_anim(self.root, 0.22, _phase1_frame, _phase1_done, ease_out_cubic, self._launch_holder)

    def _save_all_settings(self):
        data = {
            "theme": self.current_theme,
            "alpha": round(self.user_alpha, 2),
        }
        try:
            if self.root.winfo_exists():
                data["win_x"] = int(self.root.winfo_x())
                data["win_y"] = int(self.root.winfo_y())
        except Exception:
            pass
        save_user_settings(data)

    def _on_close(self):
        self._save_all_settings()
        self.root.destroy()

    def _attach_grid_backdrop(self, container):
        """싸이월드 테마 전용 회색 모눈(체크) 배경 캔버스를 배치합니다."""
        grid_bg = COLORS.get("grid_bg")
        grid_line = COLORS.get("grid_line")
        if not grid_bg:
            return None
        canvas = tk.Canvas(container, bg=grid_bg, highlightthickness=0, bd=0)
        canvas.place(relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

        def _redraw_grid(event=None):
            canvas.delete("cy_grid")
            w = canvas.winfo_width()
            h = canvas.winfo_height()
            if w <= 1 or h <= 1:
                return
            step = 10
            for x in range(0, w + step, step):
                canvas.create_line(x, 0, x, h, fill=grid_line, tags="cy_grid")
            for y in range(0, h + step, step):
                canvas.create_line(0, y, w, y, fill=grid_line, tags="cy_grid")

        canvas.bind("<Configure>", _redraw_grid)
        container.after(10, _redraw_grid)
        return canvas

    def _build_main_ui(self, restore_mode="basic", restore_tab=0, apply_alpha=True, show_skeleton_first=False):
        self._ui_generation = getattr(self, "_ui_generation", 0) + 1
        has_grid = bool(COLORS.get("grid_bg"))
        self.root.configure(bg=COLORS["grid_bg"] if has_grid else COLORS["bg"])
        if apply_alpha:
            try:
                self.root.attributes("-alpha", self.user_alpha)
            except Exception:
                pass

        self.copy_texts = {}
        self.drawer_open = False
        self._configure_styles()

        # 싸이월드 회색 체크 배경 + 내부 청록 창(미니홈피 표지) 래퍼
        self.bg_canvas = self._attach_grid_backdrop(self.root)
        if has_grid:
            self.app_shell = tk.Frame(
                self.root,
                bg=COLORS["bg"],
                highlightbackground=COLORS["shell_border"],
                highlightcolor=COLORS["shell_border"],
                highlightthickness=1,
            )
            self.app_shell.pack(expand=True, fill="both", padx=9, pady=9)
        else:
            self.app_shell = tk.Frame(self.root, bg=COLORS["bg"])
            self.app_shell.pack(expand=True, fill="both")

        # 상단 헤더 바
        self.top_bar = tk.Frame(self.app_shell, bg=COLORS["bg"])
        self.top_bar.pack(fill="x", padx=10, pady=(7, 3))

        self.btn_menu = tk.Button(
            self.top_bar,
            text="☰",
            bg=COLORS["bg"],
            fg=COLORS["text"],
            activebackground=COLORS["tab_bar"],
            activeforeground=COLORS["text"],
            bd=0,
            relief="flat",
            font=(FONT_FAMILY, 12, "bold"),
            cursor="hand2",
            padx=6,
            pady=1,
            command=self.toggle_drawer,
        )
        self.btn_menu.pack(side="left", padx=(0, 5))
        add_hover(self.btn_menu, COLORS["bg"], COLORS["tab_bar"])

        title_map = {"basic": "DrSongCalc", "icu": "중환자실 (ICU)", "dilution": "주사제 희석 (IV Dilution)"}
        self.lbl_app_title = tk.Label(
            self.top_bar, text=title_map.get(restore_mode, "DrSongCalc"), bg=COLORS["bg"], fg=COLORS["text"],
            font=(FONT_FAMILY, 10, "bold"),
        )
        self.lbl_app_title.pack(side="left")

        pin_frame = tk.Frame(self.top_bar, bg=COLORS["bg"])
        pin_frame.pack(side="right")

        self.lbl_topmost = tk.Label(
            pin_frame, text="항상 위에 고정", bg=COLORS["bg"], fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 8, "bold"), cursor="hand2",
        )
        self.lbl_topmost.pack(side="left", padx=(0, 6))

        self.toggle_switch = ToggleSwitch(
            pin_frame, variable=self.topmost_var, command=self.toggle_topmost,
            width=36, height=19, bg=COLORS["bg"],
        )
        self.toggle_switch.pack(side="left")
        self.lbl_topmost.bind("<Button-1>", lambda e: self.toggle_switch.toggle())

        # 메인 모드 컨테이너
        self.mode_host = tk.Frame(self.app_shell, bg=COLORS["bg"])
        self.mode_host.pack(expand=True, fill="both")

        self.basic_container = None
        self.tab_view = None
        self.icu_view = None
        self.dilution_view = None
        self.current_mode = restore_mode

        if show_skeleton_first:
            skel_kind = "basic" if restore_mode == "basic" else "icu"
            self._skeleton = SkeletonOverlay(self.mode_host, mode=skel_kind)
            self._skeleton.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
        else:
            self._ensure_mode_built(restore_mode)
            if restore_mode == "icu":
                self.icu_view.pack(expand=True, fill="both")
            elif restore_mode == "dilution":
                self.dilution_view.pack(expand=True, fill="both")
            else:
                self.basic_container.pack(expand=True, fill="both")
                if restore_tab and 0 <= restore_tab < len(self.tab_view.tabs):
                    self.tab_view.select(restore_tab, animate=False)
            # 나머지 숨겨진 모드는 백그라운드에서 순차 준비
            self._schedule_background_builds(restore_mode)

        # Windows 10 스타일 좌측 햄버거 드로어 (회색 가림막 없음!)
        self._build_drawer()

    def _ensure_mode_built(self, mode_key):
        if mode_key == "basic":
            if self.basic_container is None:
                self.basic_container = tk.Frame(self.mode_host, bg=COLORS["bg"])
                self.tab_view = SlidingTabView(self.basic_container, on_change=self.on_tab_change)
                self.tab_view.pack(expand=True, fill="both", pady=(0, 6))

                self.tab4 = self.tab_view.add_tab("❖ 일반")
                self.tab1 = self.tab_view.add_tab("⟷ 기간")
                self.tab2 = self.tab_view.add_tab("▷ N일 후")
                self.tab3 = self.tab_view.add_tab("◁ N일 전")
                self.tab5 = self.tab_view.add_tab("✚ 의학")

                self.build_tab4()
                self.build_tab1()
                self.build_tab2()
                self.build_tab3()
                self.build_tab5()
        elif mode_key == "icu":
            if self.icu_view is None:
                self.icu_view = ICUCalculatorView(self.mode_host, self)
        elif mode_key == "dilution":
            if self.dilution_view is None:
                self.dilution_view = IVDilutionView(self.mode_host, self)

    def _schedule_background_builds(self, active_mode):
        others = [m for m in ("basic", "icu", "dilution") if m != active_mode]
        gen = getattr(self, "_ui_generation", 0)
        for idx, m_key in enumerate(others):
            def _bg_build(k=m_key, g=gen):
                if getattr(self, "_ui_generation", 0) != g or self._theme_switching:
                    return
                try:
                    self._ensure_mode_built(k)
                except Exception:
                    pass
            self.root.after(140 + idx * 140, _bg_build)

    def _set_window_alpha(self, alpha_val, extra_win=None):
        a = max(0.05, min(1.0, float(alpha_val)))
        try:
            self.root.attributes("-alpha", a)
        except Exception:
            pass
        if extra_win is not None:
            try:
                if extra_win.winfo_exists():
                    extra_win.attributes("-alpha", a)
            except Exception:
                pass

    def _on_alpha_slide(self, val):
        try:
            pct = int(round(float(val)))
        except Exception:
            return
        pct = max(55, min(100, pct))
        self.user_alpha = pct / 100.0
        if hasattr(self, "lbl_alpha_val") and self.lbl_alpha_val.winfo_exists():
            self.lbl_alpha_val.configure(text=f"{pct}%")
        self._set_window_alpha(self.user_alpha)

    def _save_alpha_setting(self, event=None):
        self._save_all_settings()

    def apply_theme(self, theme_key, about_dlg=None):
        if self._theme_switching or theme_key not in THEMES or theme_key == self.current_theme:
            return

        self._theme_switching = True
        prev_mode = self.current_mode
        prev_tab = getattr(self.tab_view, "current_index", 0) if self.tab_view is not None else 0
        prev_topmost = self.topmost_var.get()

        self.current_theme = theme_key
        COLORS.clear()
        COLORS.update(THEMES[theme_key]["colors"])
        self._save_all_settings()

        for holder in (self._drawer_holder, self._resize_holder, self._skel_exit_holder, self._fade_holder):
            if holder[0] is not None:
                try:
                    self.root.after_cancel(holder[0])
                except Exception:
                    pass
                holder[0] = None

        # 정보 창 자체는 닫지 않고 내부 색상만 즉시 갱신 (팝업 깜빡임 제거!)
        if about_dlg is not None:
            try:
                if about_dlg.winfo_exists():
                    self._populate_about_dialog(about_dlg)
            except Exception:
                pass

        for attr in ("app_shell", "bg_canvas", "top_bar", "mode_host", "drawer_shell", "_skeleton"):
            widget = getattr(self, attr, None)
            if widget is not None:
                try:
                    widget.destroy()
                except Exception:
                    pass
                setattr(self, attr, None)

        # 1) 알파 페이드 없이 즉시 새 테마 껍데기 + 스켈레톤 표시 (모드 전환과 동일한 부드러운 흐름)
        self._build_main_ui(
            restore_mode=prev_mode,
            restore_tab=prev_tab,
            apply_alpha=True,
            show_skeleton_first=True,
        )
        self.topmost_var.set(prev_topmost)
        self.toggle_topmost()
        self._keep_dialog_on_top(about_dlg)



        self.root.update_idletasks()

        # 2) 스켈레톤이 화면에 그려진 직후 현재 모드만 생성 → 스켈레톤 슬라이드 퇴장 + 순차 Slide-Up
        def _hydrate_active_mode():
            self._ensure_mode_built(prev_mode)
            target_view = None
            if prev_mode == "icu":
                self.icu_view.pack(expand=True, fill="both")
                self.icu_view.prepare_entrance()
                target_view = self.icu_view
            elif prev_mode == "dilution":
                self.dilution_view.pack(expand=True, fill="both")
                self.dilution_view.prepare_entrance()
                target_view = self.dilution_view
            else:
                self.basic_container.pack(expand=True, fill="both")
                if prev_tab and 0 <= prev_tab < len(self.tab_view.tabs):
                    self.tab_view.select(prev_tab, animate=False)

            skel = self._skeleton
            if skel is not None:
                skel.lift()
                self.mode_host.update_idletasks()
                skel_h = max(240, self.mode_host.winfo_height())

                if target_view is not None:
                    self.root.after(20, target_view.play_entrance_animation)

                def _skel_slide(p):
                    try:
                        if skel.winfo_exists():
                            skel.place(x=0, y=-int(skel_h * p), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
                    except Exception:
                        pass

                def _skel_done():
                    try:
                        if skel.winfo_exists():
                            skel.destroy()
                    except Exception:
                        pass
                    if self._skeleton is skel:
                        self._skeleton = None
                    self._theme_switching = False
                    self._keep_dialog_on_top(about_dlg)
                    self._schedule_background_builds(prev_mode)

                run_smooth_anim(self.root, 0.18, _skel_slide, _skel_done, ease_out_cubic, self._skel_exit_holder)
            else:
                if target_view is not None:
                    target_view.play_entrance_animation()
                self._theme_switching = False
                self._schedule_background_builds(prev_mode)

        self.root.after(30, _hydrate_active_mode)

    # --------------------------------------------------------------------------
    # Windows 10 스타일 햄버거 슬라이드 드로어 (가림막 없이 깔끔하게 오버레이)
    # --------------------------------------------------------------------------
    def _build_drawer(self):
        self.drawer_width = 225

        # 드로어 본체 + 우측 미세 그림자 선 (외부 회색 가림막 제거)
        self.drawer_shell = tk.Frame(self.root, bg=COLORS["tab_hover"])
        self.drawer = tk.Frame(self.drawer_shell, bg=COLORS["drawer_bg"])
        self.drawer.pack(fill="both", expand=True, padx=(0, 2))

        d_top = tk.Frame(self.drawer, bg=COLORS["drawer_bg"], padx=10, pady=8)
        d_top.pack(fill="x")
        btn_close = tk.Button(
            d_top, text="☰", bg=COLORS["drawer_bg"], fg=COLORS["text"],
            activebackground=COLORS["tab_bar"], bd=0, relief="flat",
            font=(FONT_FAMILY, 12, "bold"), cursor="hand2", padx=6, pady=1,
            command=self.close_drawer,
        )
        btn_close.pack(side="left")
        add_hover(btn_close, COLORS["drawer_bg"], COLORS["tab_bar"])

        tk.Label(
            d_top, text="모드 선택", bg=COLORS["drawer_bg"], fg=COLORS["text"],
            font=(FONT_FAMILY, 10, "bold"),
        ).pack(side="left", padx=(6, 0))

        tk.Label(
            self.drawer, text="계산기", bg=COLORS["drawer_bg"], fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 8, "bold"), anchor="w", padx=14, pady=4,
        ).pack(fill="x")

        self.drawer_items = {}
        self._add_drawer_item("basic", "❖", "기본 계산기", "일반 · 날짜 · 의학 5개 탭")
        self._add_drawer_item("icu", "🏥", "중환자실 (ICU)", "지속주입 약물 · 수액 · 역산")
        self._add_drawer_item("dilution", "💉", "주사제 희석", "항생제·철분·전해질 수액 가이드")

        bottom_area = tk.Frame(self.drawer, bg=COLORS["drawer_bg"])
        bottom_area.pack(side="bottom", fill="x")

        tk.Frame(bottom_area, bg=COLORS["border"], height=1).pack(fill="x", padx=12, pady=(0, 8))

        # 창 투명도 슬라이더 (55% ~ 100%, 자동 저장)
        alpha_box = tk.Frame(bottom_area, bg=COLORS["drawer_bg"])
        alpha_box.pack(fill="x", padx=14, pady=(0, 8))

        alpha_hdr = tk.Frame(alpha_box, bg=COLORS["drawer_bg"])
        alpha_hdr.pack(fill="x", pady=(0, 3))
        tk.Label(
            alpha_hdr, text="🌗 창 투명도", bg=COLORS["drawer_bg"], fg=COLORS["text"],
            font=(FONT_FAMILY, 8, "bold"),
        ).pack(side="left")
        init_pct = int(round(self.user_alpha * 100))
        self.lbl_alpha_val = tk.Label(
            alpha_hdr, text=f"{init_pct}%", bg=COLORS["drawer_bg"], fg=COLORS["primary"],
            font=(FONT_FAMILY, 8, "bold"),
        )
        self.lbl_alpha_val.pack(side="right")

        self.alpha_scale = ttk.Scale(
            alpha_box, from_=55, to=100, orient="horizontal",
            style="Clean.Horizontal.TScale", command=self._on_alpha_slide,
        )
        self.alpha_scale.set(init_pct)
        self.alpha_scale.pack(fill="x")
        self.alpha_scale.bind("<ButtonRelease-1>", self._save_alpha_setting)

        tk.Frame(bottom_area, bg=COLORS["border"], height=1).pack(fill="x", padx=12, pady=(0, 6))

        about_row = tk.Frame(bottom_area, bg=COLORS["drawer_bg"], cursor="hand2")
        about_row.pack(fill="x", padx=6, pady=(0, 2))
        lbl_about = tk.Label(
            about_row,
            text="ⓘ  정보 (About)",
            bg=COLORS["drawer_bg"],
            fg=COLORS["text"],
            font=(FONT_FAMILY, 9, "bold"),
            anchor="w",
            padx=10,
            pady=7,
            cursor="hand2",
        )
        lbl_about.pack(fill="x")
        for w in (about_row, lbl_about):
            w.bind("<Button-1>", lambda e: self.show_about_dialog())
            w.bind("<Enter>", lambda e: (about_row.configure(bg=COLORS["tab_bar"]), lbl_about.configure(bg=COLORS["tab_bar"])))
            w.bind("<Leave>", lambda e: (about_row.configure(bg=COLORS["drawer_bg"]), lbl_about.configure(bg=COLORS["drawer_bg"])))

        tk.Label(
            bottom_area,
            text="원내 제형 기본값은\n이 PC에 자동 저장됩니다.",
            bg=COLORS["drawer_bg"],
            fg=COLORS["text_light"],
            font=(FONT_FAMILY, 8),
            justify="left",
            anchor="w",
            padx=14,
        ).pack(fill="x", pady=(4, 10))

        self._refresh_drawer_highlight()

    def _add_drawer_item(self, mode_key, icon, title, subtitle):
        row = tk.Frame(self.drawer, bg=COLORS["drawer_bg"], cursor="hand2")
        row.pack(fill="x", padx=6, pady=3)

        indicator = tk.Frame(row, bg=COLORS["drawer_bg"], width=4)
        indicator.pack(side="left", fill="y", pady=6)

        content = tk.Frame(row, bg=COLORS["drawer_bg"], padx=9, pady=7)
        content.pack(side="left", fill="both", expand=True)

        lbl_t = tk.Label(content, text=f"{icon}  {title}", bg=COLORS["drawer_bg"], fg=COLORS["text"], font=(FONT_FAMILY, 9, "bold"), anchor="w")
        lbl_t.pack(fill="x")
        lbl_s = tk.Label(content, text=subtitle, bg=COLORS["drawer_bg"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8), anchor="w")
        lbl_s.pack(fill="x")

        widgets = (row, content, lbl_t, lbl_s)
        for w in widgets:
            w.bind("<Button-1>", lambda e, k=mode_key: self.switch_mode(k))
            w.bind("<Enter>", lambda e, ws=widgets, k=mode_key: self._hover_drawer_item(ws, k, True))
            w.bind("<Leave>", lambda e, ws=widgets, k=mode_key: self._hover_drawer_item(ws, k, False))

        self.drawer_items[mode_key] = (indicator, widgets)

    def _hover_drawer_item(self, widgets, mode_key, entering):
        if mode_key == self.current_mode:
            bg = COLORS["primary_soft"]
        else:
            bg = COLORS["tab_bar"] if entering else COLORS["drawer_bg"]
        for w in widgets:
            w.configure(bg=bg)

    def _refresh_drawer_highlight(self):
        for k, (indicator, widgets) in self.drawer_items.items():
            active = k == self.current_mode
            bg = COLORS["primary_soft"] if active else COLORS["drawer_bg"]
            indicator.configure(bg=COLORS["primary"] if active else bg)
            for w in widgets:
                w.configure(bg=bg)

    def _is_descendant(self, widget, ancestor):
        curr = widget
        while curr is not None:
            if curr == ancestor:
                return True
            curr = getattr(curr, "master", None)
        return False

    def _on_root_click(self, event):
        if not self.drawer_open:
            return
        w = event.widget
        if w == self.btn_menu or self._is_descendant(w, self.drawer_shell):
            return
        self.close_drawer()

    def toggle_drawer(self):
        if self.drawer_open:
            self.close_drawer()
        else:
            self.open_drawer()

    def open_drawer(self):
        if self.drawer_open:
            return
        self.drawer_open = True
        self._refresh_drawer_highlight()
        self.drawer_shell.place(x=-self.drawer_width, y=0, width=self.drawer_width, relheight=1.0)
        self.drawer_shell.lift()
        self._animate_drawer(-self.drawer_width, 0)

    def close_drawer(self):
        if not self.drawer_open:
            return
        self.drawer_open = False
        self._animate_drawer(0, -self.drawer_width, hide_after=True)

    def show_about_dialog(self, pos=None, initial_alpha=None):
        self.close_drawer()
        dlg = tk.Toplevel(self.root)
        dlg.withdraw()
        dlg.title("정보 · DrSongCalc")
        dlg.resizable(False, False)
        try:
            dlg.iconbitmap(resource_path("favicon.ico"))
        except Exception:
            pass
        try:
            dlg.attributes("-alpha", self.user_alpha if initial_alpha is None else initial_alpha)
        except Exception:
            pass

        self._populate_about_dialog(dlg)
        self.root.update_idletasks()
        dlg.update_idletasks()

        w, h = 360, 448
        if pos is not None:
            rx, ry = pos
        else:
            px = self.root.winfo_x()
            py = self.root.winfo_y()
            pw = self.root.winfo_width()
            ph = self.root.winfo_height()
            rx = px + (pw - w) // 2
            ry = py + (ph - h) // 2
            # 멀티모니터 전체 가상 화면 영역 기준으로 보정 (좌/우/상/하 세컨모니터 모두 지원)
            try:
                user32 = ctypes.windll.user32
                vx = user32.GetSystemMetrics(76)   # SM_XVIRTUALSCREEN
                vy = user32.GetSystemMetrics(77)   # SM_YVIRTUALSCREEN
                vw = user32.GetSystemMetrics(78)   # SM_CXVIRTUALSCREEN
                vh = user32.GetSystemMetrics(79)   # SM_CYVIRTUALSCREEN
                if vw > 0 and vh > 0:
                    rx = max(vx + 10, min(rx, vx + vw - w - 10))
                    ry = max(vy + 10, min(ry, vy + vh - h - 40))
            except Exception:
                pass

        dlg.geometry(f"{w}x{h}+{int(rx)}+{int(ry)}")
        dlg.transient(self.root)
        dlg.deiconify()
        dlg.grab_set()
        dlg.bind("<Escape>", lambda e: dlg.destroy())
        self._keep_dialog_on_top(dlg)
        return dlg

    def _keep_dialog_on_top(self, dlg):
        if dlg is None:
            return
        try:
            if not dlg.winfo_exists():
                return
            dlg.attributes("-topmost", bool(self.topmost_var.get()))
            dlg.lift(self.root)
            dlg.focus_force()
        except Exception:
            pass

    def _populate_about_dialog(self, dlg):
        """정보 창 자체를 닫지 않고 내부 콘텐츠만 새 테마로 즉시 다시 그립니다."""
        for child in dlg.winfo_children():
            try:
                child.destroy()
            except Exception:
                pass

        has_grid = bool(COLORS.get("grid_bg"))
        dlg.configure(bg=COLORS["grid_bg"] if has_grid else COLORS["bg"])

        if has_grid:
            self._attach_grid_backdrop(dlg)
            dlg_shell = tk.Frame(
                dlg, bg=COLORS["bg"],
                highlightbackground=COLORS["shell_border"], highlightcolor=COLORS["shell_border"],
                highlightthickness=1,
            )
            dlg_shell.pack(fill="both", expand=True, padx=8, pady=8)
            card_parent = dlg_shell
            card_pad = 8
        else:
            card_parent = dlg
            card_pad = 12

        card = tk.Frame(
            card_parent, bg=COLORS["card"],
            highlightbackground=COLORS["border"], highlightcolor=COLORS["border"],
            highlightthickness=1, padx=18, pady=15,
        )
        card.pack(fill="both", expand=True, padx=card_pad, pady=card_pad)

        tk.Label(
            card, text="DrSongCalc", bg=COLORS["card"], fg=COLORS["primary"],
            font=(FONT_FAMILY, 13, "bold"),
        ).pack(anchor="center")

        tk.Label(
            card, text="제작자 : 내과 송선생", bg=COLORS["primary_soft"], fg=COLORS["primary"],
            font=(FONT_FAMILY, 9, "bold"), padx=10, pady=3,
        ).pack(anchor="center", pady=(5, 9))

        tk.Label(
            card,
            text="MDCalc, GlobalRPH 등 세상의 온갖 좋은 사이트들을\n양심 없이 알뜰하게 불펌·참고하여\n오프라인에서도 굴러가게 빚어냈습니다.",
            bg=COLORS["card"],
            fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 8),
            justify="center",
            wraplength=300,
        ).pack(anchor="center", pady=(0, 12))

        # 테마 선택 영역
        tk.Label(
            card, text="🎨 테마 선택 (자동 저장)", bg=COLORS["card"], fg=COLORS["text"],
            font=(FONT_FAMILY, 8, "bold"), anchor="w",
        ).pack(fill="x", pady=(0, 5))

        theme_grid = tk.Frame(card, bg=COLORS["card"])
        theme_grid.pack(fill="x", pady=(0, 12))
        for col_i in range(2):
            theme_grid.columnconfigure(col_i, weight=1, uniform="theme_col")

        for idx, (t_key, t_info) in enumerate(THEMES.items()):
            row_i, col_i = divmod(idx, 2)
            selected = (t_key == self.current_theme)
            box_bg = COLORS["primary_soft"] if selected else COLORS["secondary"]
            box_bd = COLORS["primary"] if selected else COLORS["border"]
            bd_thick = 2 if selected else 1

            t_box = tk.Frame(
                theme_grid,
                bg=box_bg,
                highlightbackground=box_bd,
                highlightcolor=box_bd,
                highlightthickness=bd_thick,
                padx=6,
                pady=8,
                cursor="hand2",
            )
            t_box.grid(
                row=row_i, column=col_i, sticky="nsew",
                padx=(0 if col_i == 0 else 5, 0),
                pady=(0 if row_i == 0 else 5, 0),
            )

            swatch_row = tk.Frame(t_box, bg=box_bg, cursor="hand2")
            swatch_row.pack(anchor="center", pady=(0, 5))
            sw1 = tk.Frame(
                swatch_row, bg=t_info["swatch"], width=18, height=11,
                highlightbackground=COLORS["border"], highlightthickness=1, cursor="hand2",
            )
            sw1.pack(side="left", padx=(0, 2))
            sw1.pack_propagate(False)
            sw2 = tk.Frame(
                swatch_row, bg=t_info["swatch2"], width=12, height=11,
                highlightbackground=COLORS["border"], highlightthickness=1, cursor="hand2",
            )
            sw2.pack(side="left")
            sw2.pack_propagate(False)

            name_txt = f"✓ {t_info['name']}" if selected else t_info["name"]
            lbl_tn = tk.Label(
                t_box, text=name_txt, bg=box_bg,
                fg=COLORS["primary"] if selected else COLORS["text"],
                font=(FONT_FAMILY, 8, "bold"), cursor="hand2",
            )
            lbl_tn.pack(anchor="center")

            click_targets = (t_box, swatch_row, sw1, sw2, lbl_tn)
            for w_item in click_targets:
                w_item.bind("<Button-1>", lambda e, k=t_key: self.apply_theme(k, about_dlg=dlg))

        # 숨겨진 Easter Egg 영역 (클릭 시 공개)
        egg_frame = tk.Frame(
            card, bg=COLORS["secondary"],
            highlightbackground=COLORS["border"], highlightthickness=1,
            padx=10, pady=8, cursor="hand2",
        )
        egg_frame.pack(fill="x", pady=(0, 12))

        egg_revealed = {"done": False}
        lbl_egg = tk.Label(
            egg_frame,
            text="✨ 내과 송선생의 진심 보기 (클릭)",
            bg=COLORS["secondary"],
            fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 8, "bold"),
            justify="center",
            wraplength=280,
            cursor="hand2",
        )
        lbl_egg.pack()

        def reveal_egg(event=None):
            if not egg_revealed["done"]:
                egg_revealed["done"] = True
                egg_frame.configure(bg="#FDF2F8", highlightbackground="#F9A8D4")
                lbl_egg.configure(
                    text="💉 다들 내과 빨리 그만두고 미용하세요...\n(진심입니다. 피부·미용으로 탈출 기원 ✨)",
                    bg="#FDF2F8",
                    fg="#BE185D",
                    font=(FONT_FAMILY, 9, "bold"),
                )
            else:
                egg_revealed["done"] = False
                egg_frame.configure(bg=COLORS["secondary"], highlightbackground=COLORS["border"])
                lbl_egg.configure(
                    text="✨ 내과 송선생의 진심 보기 (클릭)",
                    bg=COLORS["secondary"],
                    fg=COLORS["text_muted"],
                    font=(FONT_FAMILY, 8, "bold"),
                )

        egg_frame.bind("<Button-1>", reveal_egg)
        lbl_egg.bind("<Button-1>", reveal_egg)

        self.create_button(card, "닫기", dlg.destroy, "primary", pady=5).pack(fill="x")


    def _animate_drawer(self, start_x, end_x, hide_after=False):
        def on_frame(p):
            x = start_x + (end_x - start_x) * p
            self.drawer_shell.place(x=int(x), y=0, width=self.drawer_width, relheight=1.0)

        def on_done():
            if hide_after:
                self.drawer_shell.place_forget()

        run_smooth_anim(self.root, 0.17, on_frame, on_done, ease_out_cubic, self._drawer_holder)

    def switch_mode(self, mode_key):
        self.close_drawer()
        if mode_key == self.current_mode:
            return

        if self._resize_holder[0] is not None:
            try:
                self.root.after_cancel(self._resize_holder[0])
            except Exception:
                pass
            self._resize_holder[0] = None

        self.current_mode = mode_key
        size_map = {"basic": self.BASIC_SIZE, "icu": self.ICU_SIZE, "dilution": self.DILUTION_SIZE}
        title_map = {"basic": "DrSongCalc", "icu": "중환자실 (ICU)", "dilution": "주사제 희석 (IV Dilution)"}
        target_w, target_h = size_map[mode_key]

        try:
            start_w = self.root.winfo_width()
            start_h = self.root.winfo_height()
            if start_w < 100 or start_h < 100:
                start_w, start_h = self.BASIC_SIZE
        except Exception:
            start_w, start_h = self.BASIC_SIZE

        if self._skel_exit_holder[0] is not None:
            try:
                self.root.after_cancel(self._skel_exit_holder[0])
            except Exception:
                pass
            self._skel_exit_holder[0] = None

        # 1) 현재 화면을 가벼운 스켈레톤 오버레이로 교체해 리사이즈 중 버벅임 제거
        for v in (self.basic_container, self.icu_view, self.dilution_view):
            if v is not None:
                v.pack_forget()
        if self._skeleton is not None:
            try:
                self._skeleton.destroy()
            except Exception:
                pass
        skel_kind = "basic" if mode_key == "basic" else "icu"
        self._skeleton = SkeletonOverlay(self.mode_host, mode=skel_kind)
        self._skeleton.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

        self.lbl_app_title.configure(text=title_map[mode_key])
        if mode_key == "basic":
            self.root.minsize(375, 485)
        else:
            self.root.minsize(680, 520)

        # 2) 창 크기 부드러운 시간 기반 리사이즈 트랜지션
        self.root.update_idletasks()

        def on_frame(p):
            cur_w = int(start_w + (target_w - start_w) * p)
            cur_h = int(start_h + (target_h - start_h) * p)
            self.root.geometry(f"{cur_w}x{cur_h}")

        def on_done():
            # 목표 뷰가 아직 백그라운드 생성 전이면 즉시 생성
            self._ensure_mode_built(mode_key)
            # 목표 뷰를 스켈레톤 아래에 먼저 배치하고 순차 Slide-Up 준비
            target_view = None
            if mode_key == "icu":
                self.icu_view.pack(expand=True, fill="both")
                self.icu_view.prepare_entrance()
                target_view = self.icu_view
            elif mode_key == "dilution":
                self.dilution_view.pack(expand=True, fill="both")
                self.dilution_view.prepare_entrance()
                target_view = self.dilution_view
            else:
                self.basic_container.pack(expand=True, fill="both")
                if self.tab_view.current_index == 0:
                    self.root.focus_set()

            skel = self._skeleton
            if skel is not None:
                skel.lift()
                self.mode_host.update_idletasks()
                skel_h = max(240, self.mode_host.winfo_height())

                # 스켈레톤을 위로 부드럽게 밀어내며 동시에 구역별 Staggered Slide-Up 시작
                if target_view is not None:
                    self.root.after(20, target_view.play_entrance_animation)

                def _skel_slide(p):
                    try:
                        if skel.winfo_exists():
                            skel.place(x=0, y=-int(skel_h * p), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
                    except Exception:
                        pass

                def _skel_done():
                    try:
                        if skel.winfo_exists():
                            skel.destroy()
                    except Exception:
                        pass
                    if self._skeleton is skel:
                        self._skeleton = None

                run_smooth_anim(self.root, 0.16, _skel_slide, _skel_done, ease_out_cubic, self._skel_exit_holder)
            elif target_view is not None:
                target_view.play_entrance_animation()

        run_smooth_anim(self.root, 0.20, on_frame, on_done, ease_in_out_cubic, self._resize_holder)

    # --------------------------------------------------------------------------
    # 스타일 & UI 헬퍼
    # --------------------------------------------------------------------------
    def _configure_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        self.root.option_add("*Font", (FONT_FAMILY, 9))
        self.root.option_add("*TCombobox*Listbox.font", (FONT_FAMILY, 9))

        style.configure(
            "Card.TRadiobutton",
            background=COLORS["card"],
            foreground=COLORS["text"],
            font=(FONT_FAMILY, 9),
        )
        style.map("Card.TRadiobutton", background=[("active", COLORS["card"])])
        style.configure(
            "Card.TCheckbutton",
            background=COLORS["card"],
            foreground=COLORS["text"],
            font=(FONT_FAMILY, 9),
        )
        style.map("Card.TCheckbutton", background=[("active", COLORS["card"])])

        style.configure(
            "Clean.Horizontal.TScale",
            background=COLORS["drawer_bg"],
            troughcolor=COLORS["tab_bar"],
            sliderthickness=14,
            borderwidth=0,
        )
        style.configure(
            "Clean.TEntry",
            fieldbackground="#FFFFFF",
            foreground=COLORS["text"],
            bordercolor=COLORS["border_strong"],
            lightcolor=COLORS["primary"],
            darkcolor=COLORS["border_strong"],
            padding=(5, 3),
        )
        style.configure(
            "Clean.TCombobox",
            fieldbackground="#FFFFFF",
            background="#FFFFFF",
            foreground=COLORS["text"],
            bordercolor=COLORS["border_strong"],
            arrowsize=12,
            padding=(5, 3),
        )

    def create_card(self, parent, padx=10, pady=(6, 6), inner_pad=(12, 10)):
        outer = tk.Frame(
            parent,
            bg=COLORS["card"],
            highlightbackground=COLORS["border"],
            highlightcolor=COLORS["border"],
            highlightthickness=1,
        )
        outer.pack(fill="x", padx=padx, pady=pady)
        inner = tk.Frame(outer, bg=COLORS["card"])
        inner.pack(fill="both", expand=True, padx=inner_pad[0], pady=inner_pad[1])
        return inner

    def create_card_header(self, card, title, subtitle):
        tk.Label(
            card,
            text=title,
            bg=COLORS["card"],
            fg=COLORS["text"],
            font=(FONT_FAMILY, 10, "bold"),
            justify="center",
        ).pack(anchor="center")
        tk.Label(
            card,
            text=subtitle,
            bg=COLORS["card"],
            fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 8),
            justify="center",
            wraplength=325,
        ).pack(anchor="center", pady=(2, 8))

    def create_button(self, parent, text, command, variant="primary", width=None, padx=12, pady=5):
        if variant == "primary":
            bg, hover, fg, border = COLORS["primary"], COLORS["primary_hover"], "#FFFFFF", COLORS["primary"]
        elif variant == "secondary":
            bg, hover, fg, border = COLORS["secondary"], COLORS["secondary_hover"], COLORS["text"], COLORS["border_strong"]
        else:
            bg, hover, fg, border = COLORS["card"], COLORS["primary_soft"], COLORS["primary"], COLORS["primary_border"]

        btn = tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            activebackground=hover,
            activeforeground=fg,
            font=(FONT_FAMILY, 9, "bold"),
            bd=0,
            relief="flat",
            highlightbackground=border,
            highlightcolor=border,
            highlightthickness=1,
            cursor="hand2",
            padx=padx,
            pady=pady,
        )
        if width is not None:
            btn.configure(width=width)
        add_hover(btn, bg, hover)
        return btn

    def create_result_box(self, parent, key, placeholder="결과가 여기에 표시됩니다.", padx=10, pady=(2, 8)):
        box = tk.Frame(
            parent,
            bg=COLORS["primary_soft"],
            highlightbackground=COLORS["primary_border"],
            highlightcolor=COLORS["primary_border"],
            highlightthickness=1,
        )
        box.pack(fill="x", padx=padx, pady=pady)

        header = tk.Frame(box, bg=COLORS["primary_soft"])
        header.pack(fill="x", padx=10, pady=(6, 2))

        tk.Label(
            header, text="계산 결과", bg=COLORS["primary_soft"], fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 8, "bold"),
        ).pack(side="left")

        copy_btn = self.create_button(
            header, "📋 복사", command=lambda: self.copy_result(key, copy_btn),
            variant="ghost", padx=7, pady=1,
        )
        copy_btn.configure(font=(FONT_FAMILY, 8, "bold"))
        copy_btn.pack(side="right")

        lbl_main = tk.Label(
            box,
            text=placeholder,
            bg=COLORS["primary_soft"],
            fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 12, "bold"),
            justify="center",
            wraplength=330,
        )
        lbl_main.pack(fill="x", padx=10, pady=(2, 3))

        lbl_sub = tk.Label(
            box,
            text="",
            bg=COLORS["primary_soft"],
            fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 8),
            justify="center",
            wraplength=330,
        )
        lbl_sub.pack(fill="x", padx=10, pady=(0, 6))

        self.copy_texts[key] = ""
        return lbl_main, lbl_sub, copy_btn

    def set_result(self, key, lbl_main, lbl_sub, main_text, sub_text="", copy_text=None, color=None):
        lbl_main.configure(text=main_text, fg=color or COLORS["primary"])
        lbl_sub.configure(text=sub_text, fg=color if (sub_text and color) else COLORS["text_muted"])
        if copy_text is None:
            copy_text = f"{main_text} ({sub_text})" if sub_text else main_text
        self.copy_texts[key] = copy_text

    def reset_result(self, key, lbl_main, lbl_sub, placeholder="결과가 여기에 표시됩니다."):
        lbl_main.configure(text=placeholder, fg=COLORS["text_muted"])
        lbl_sub.configure(text="", fg=COLORS["text_muted"])
        self.copy_texts[key] = ""

    def copy_result(self, key, btn_widget):
        text = self.copy_texts.get(key, "").strip()
        if not text:
            orig_text = btn_widget.cget("text")
            btn_widget.configure(text="결과 없음")
            self.root.after(1000, lambda: self._safe_btn_text(btn_widget, orig_text))
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.root.update()
        btn_widget.configure(text="복사됨 ✓", fg=COLORS["success"])
        self.root.after(1200, lambda: self._safe_btn_text(btn_widget, "📋 복사", COLORS["primary"]))

    def _safe_btn_text(self, btn, text, fg=None):
        try:
            if btn.winfo_exists():
                btn.configure(text=text)
                if fg is not None:
                    btn.configure(fg=fg)
        except tk.TclError:
            pass

    def bind_enter(self, widgets, callback):
        for w in widgets:
            w.bind("<Return>", lambda e: callback())
            w.bind("<KP_Enter>", lambda e: callback())

    def parse_number(self, entry, field_name, allow_zero=False, min_val=None, max_val=None):
        raw = entry.get().strip().replace(",", "")
        if not raw:
            raise ValueError(f"'{field_name}' 항목을 입력해주세요.")
        try:
            val = float(raw)
        except ValueError:
            raise ValueError(f"'{field_name}' 항목에 올바른 숫자를 입력해주세요.")
        if not allow_zero and val <= 0:
            raise ValueError(f"'{field_name}'은(는) 0보다 큰 값을 입력해주세요.")
        if allow_zero and val < 0:
            raise ValueError(f"'{field_name}'은(는) 0 이상의 값을 입력해주세요.")
        if min_val is not None and val < min_val:
            raise ValueError(f"'{field_name}'은(는) {min_val} 이상이어야 합니다.")
        if max_val is not None and val > max_val:
            raise ValueError(f"'{field_name}'은(는) {max_val} 이하로 입력해주세요.")
        return val

    def toggle_topmost(self):
        is_on = self.topmost_var.get()
        self.root.attributes("-topmost", is_on)
        self.lbl_topmost.configure(fg=COLORS["primary"] if is_on else COLORS["text_muted"])

    def on_tab_change(self, index):
        if index == 0 and self.current_mode == "basic":
            self.root.focus_set()

    # --------------------------------------------------------------------------
    # 날짜 입력 공통 위젯
    # --------------------------------------------------------------------------
    def create_calendar_entry(self, parent, label_text, row_idx):
        tk.Label(
            parent, text=label_text, bg=COLORS["card"], fg=COLORS["text"],
            font=(FONT_FAMILY, 9), anchor="e",
        ).grid(row=row_idx, column=0, sticky="e", pady=5, padx=(0, 10))

        entry = ttk.Entry(parent, width=15, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        entry.insert(0, date.today().strftime("%Y-%m-%d"))
        entry.grid(row=row_idx, column=1, sticky="w", pady=5, padx=(0, 6))

        btn_cal = tk.Button(
            parent, text="📅", bg=COLORS["secondary"], fg=COLORS["text"],
            activebackground=COLORS["secondary_hover"], bd=0, relief="flat",
            highlightbackground=COLORS["border_strong"], highlightcolor=COLORS["border_strong"],
            highlightthickness=1, font=(FONT_FAMILY, 9), cursor="hand2", padx=6, pady=1,
            command=lambda: MiniCalendar(self.root, entry),
        )
        btn_cal.grid(row=row_idx, column=2, sticky="w", pady=5)
        add_hover(btn_cal, COLORS["secondary"], COLORS["secondary_hover"])

        def on_key_press(event):
            # Ctrl 조합 단축키(복사/붙여넣기/전체선택)와 이동·확정 키는 기본 동작 유지
            if event.state & 0x4:
                return None
            if event.keysym in (
                "Left", "Right", "Home", "End", "Tab", "ISO_Left_Tab",
                "Return", "KP_Enter", "Escape", "Shift_L", "Shift_R",
                "Control_L", "Control_R", "Alt_L", "Alt_R",
            ):
                return None

            val = entry.get()
            is_fmt = (len(val) == 10 and val[4] == "-" and val[7] == "-")

            if event.char and event.char.isdigit() and is_fmt:
                if entry.select_present():
                    pos = entry.index("sel.first")
                    entry.select_clear()
                else:
                    pos = entry.index(tk.INSERT)
                if pos in (4, 7):
                    pos += 1
                if pos >= 10:
                    return "break"
                new_val = val[:pos] + event.char + val[pos + 1:]
                entry.delete(0, tk.END)
                entry.insert(0, new_val)
                next_pos = pos + 1
                if next_pos in (4, 7):
                    next_pos += 1
                entry.icursor(min(next_pos, 10))
                return "break"

            if event.keysym == "BackSpace" and is_fmt and not entry.select_present():
                pos = entry.index(tk.INSERT) - 1
                if pos in (4, 7):
                    pos -= 1
                if pos >= 0:
                    new_val = val[:pos] + "0" + val[pos + 1:]
                    entry.delete(0, tk.END)
                    entry.insert(0, new_val)
                    entry.icursor(pos)
                return "break"

            if event.keysym == "Delete" and is_fmt and not entry.select_present():
                pos = entry.index(tk.INSERT)
                if pos in (4, 7):
                    pos += 1
                if pos < 10:
                    new_val = val[:pos] + "0" + val[pos + 1:]
                    entry.delete(0, tk.END)
                    entry.insert(0, new_val)
                    entry.icursor(pos)
                return "break"

            # 날짜 형식 유지 중 숫자 외 일반 문자 입력 차단
            if event.char and is_fmt and not event.char.isdigit():
                return "break"
            return None

        def on_key_release(event):
            if event.keysym in ("BackSpace", "Delete", "Left", "Right", "Tab", "Return", "KP_Enter"):
                return
            text = entry.get().replace("-", "").replace(".", "").replace("/", "").strip()
            if len(text) == 8 and text.isdigit():
                try:
                    valid_date = date(int(text[:4]), int(text[4:6]), int(text[6:8]))
                    cur = entry.index(tk.INSERT)
                    entry.delete(0, tk.END)
                    entry.insert(0, valid_date.strftime("%Y-%m-%d"))
                    entry.icursor(min(cur, 10))
                except ValueError:
                    pass

        entry.bind("<KeyPress>", on_key_press)
        entry.bind("<KeyRelease>", on_key_release)
        return entry

    def _create_include_toggle(self, parent, int_var):
        """시작일 포함 여부를 ToggleSwitch + 동적 문구(시작일부터 1일 / 시작일은 0일)로 생성합니다."""
        opt_frame = tk.Frame(parent, bg=COLORS["card"])
        opt_frame.pack(anchor="center", pady=(8, 4))

        bool_var = tk.BooleanVar(value=bool(int_var.get()))
        lbl = tk.Label(
            opt_frame,
            text="시작일부터 1일" if bool_var.get() else "시작일은 0일",
            bg=COLORS["card"],
            fg=COLORS["primary"] if bool_var.get() else COLORS["text_muted"],
            font=(FONT_FAMILY, 9, "bold"),
            cursor="hand2",
        )

        def _sync_label():
            on = bool(bool_var.get())
            int_var.set(1 if on else 0)
            lbl.configure(
                text="시작일부터 1일" if on else "시작일은 0일",
                fg=COLORS["primary"] if on else COLORS["text_muted"],
            )

        sw = ToggleSwitch(
            opt_frame, variable=bool_var, command=_sync_label,
            width=36, height=19, bg=COLORS["card"],
        )
        sw.pack(side="left", padx=(0, 8))
        lbl.pack(side="left")
        lbl.bind("<Button-1>", lambda e: sw.toggle())

        def reset_toggle():
            if bool_var.get():
                sw.toggle()
            else:
                int_var.set(0)
                _sync_label()

        return sw, reset_toggle

    def get_valid_date(self, entry, field_name="날짜"):
        text = entry.get().replace("-", "").replace(".", "").replace("/", "").strip()
        if not text:
            raise ValueError(f"'{field_name}'을(를) 입력해주세요.")
        if len(text) == 8 and text.isdigit():
            try:
                return date(int(text[:4]), int(text[4:6]), int(text[6:8]))
            except ValueError:
                raise ValueError(f"'{field_name}'이(가) 존재하지 않는 날짜입니다. (YYYY-MM-DD)")
        raise ValueError(f"'{field_name}' 형식이 올바르지 않습니다. (예: 2026-12-06)")

    def set_today(self, entry):
        entry.delete(0, tk.END)
        entry.insert(0, date.today().strftime("%Y-%m-%d"))

    # ==========================================================================
    # 탭 2: 기간 계산
    # ==========================================================================
    def build_tab1(self):
        card = self.create_card(self.tab1)
        self.create_card_header(
            card, "기간 계산", "두 날짜 사이의 총 일수를 계산합니다. (Enter로 바로 계산)"
        )

        form = tk.Frame(card, bg=COLORS["card"])
        form.pack(anchor="center", pady=2)
        self.t1_start_entry = self.create_calendar_entry(form, "시작일", 0)
        self.t1_end_entry = self.create_calendar_entry(form, "종료일", 1)

        self.t1_include = tk.IntVar(value=0)
        self.t1_toggle, self._reset_t1_toggle = self._create_include_toggle(card, self.t1_include)

        btn_frame = tk.Frame(card, bg=COLORS["card"])
        btn_frame.pack(fill="x", pady=(6, 2))
        self.create_button(btn_frame, "일수 계산하기", self.calc_tab1, "primary").pack(side="left", expand=True, fill="x", padx=(0, 6))
        self.create_button(btn_frame, "초기화", self.clear_tab1, "secondary").pack(side="left")

        self.t1_result, self.t1_sub, _ = self.create_result_box(self.tab1, "tab1")
        self.bind_enter([self.t1_start_entry, self.t1_end_entry], self.calc_tab1)

    def calc_tab1(self):
        try:
            d_start = self.get_valid_date(self.t1_start_entry, "시작일")
            d_end = self.get_valid_date(self.t1_end_entry, "종료일")
            d = (d_end - d_start).days
            if self.t1_include.get() == 1:
                d += 1 if d >= 0 else -1
            status = "지남" if d >= 0 else "남음"
            main_txt = f"{abs(d)}일 {status}"
            sub_txt = f"{d_start.strftime('%Y-%m-%d')} ~ {d_end.strftime('%Y-%m-%d')}"
            self.set_result("tab1", self.t1_result, self.t1_sub, main_txt, sub_txt, copy_text=main_txt)
        except ValueError as e:
            messagebox.showerror("입력 오류", str(e))

    def clear_tab1(self):
        self.set_today(self.t1_start_entry)
        self.set_today(self.t1_end_entry)
        self._reset_t1_toggle()
        self.reset_result("tab1", self.t1_result, self.t1_sub)

    # ==========================================================================
    # 탭 3: N일 후 계산
    # ==========================================================================
    def build_tab2(self):
        card = self.create_card(self.tab2)
        self.create_card_header(
            card, "N일 후 날짜 계산", "특정 날짜로부터 며칠 후의 날짜를 계산합니다. (Enter로 바로 계산)"
        )

        form = tk.Frame(card, bg=COLORS["card"])
        form.pack(anchor="center", pady=2)
        self.t2_start_entry = self.create_calendar_entry(form, "시작일", 0)

        tk.Label(
            form, text="더할 일수", bg=COLORS["card"], fg=COLORS["text"],
            font=(FONT_FAMILY, 9), anchor="e",
        ).grid(row=1, column=0, sticky="e", pady=5, padx=(0, 10))
        self.t2_entry = ttk.Entry(form, width=15, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.t2_entry.grid(row=1, column=1, sticky="w", pady=5, padx=(0, 6))
        tk.Label(
            form, text="일 후", bg=COLORS["card"], fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 9),
        ).grid(row=1, column=2, sticky="w", pady=5)

        self.t2_include = tk.IntVar(value=0)
        self.t2_toggle, self._reset_t2_toggle = self._create_include_toggle(card, self.t2_include)

        btn_frame = tk.Frame(card, bg=COLORS["card"])
        btn_frame.pack(fill="x", pady=(6, 2))
        self.create_button(btn_frame, "날짜 계산하기", self.calc_tab2, "primary").pack(side="left", expand=True, fill="x", padx=(0, 6))
        self.create_button(btn_frame, "초기화", self.clear_tab2, "secondary").pack(side="left")

        self.t2_result, self.t2_sub, _ = self.create_result_box(self.tab2, "tab2")
        self.bind_enter([self.t2_start_entry, self.t2_entry], self.calc_tab2)

    def calc_tab2(self):
        try:
            start_date = self.get_valid_date(self.t2_start_entry, "시작일")
            raw_days = self.t2_entry.get().strip()
            if not raw_days:
                raise ValueError("'더할 일수'를 입력해주세요.")
            try:
                days_int = int(raw_days)
            except ValueError:
                raise ValueError("'더할 일수'에는 정수를 입력해주세요.")
            if days_int < 0:
                raise ValueError("'더할 일수'는 0 이상의 정수를 입력해주세요.")
            offset = days_int - 1 if (self.t2_include.get() == 1 and days_int > 0) else days_int
            r = start_date + timedelta(days=offset)
            weekdays = ["월", "화", "수", "목", "금", "토", "일"]
            main_txt = f"{r.year}년 {r.month}월 {r.day}일 ({weekdays[r.weekday()]})"
            sub_txt = r.strftime("%Y-%m-%d")
            self.set_result("tab2", self.t2_result, self.t2_sub, main_txt, sub_txt, copy_text=sub_txt)
        except (ValueError, OverflowError) as e:
            messagebox.showerror("입력 오류", str(e))

    def clear_tab2(self):
        self.set_today(self.t2_start_entry)
        self.t2_entry.delete(0, tk.END)
        self._reset_t2_toggle()
        self.reset_result("tab2", self.t2_result, self.t2_sub)

    # ==========================================================================
    # 탭 4: N일 전 계산
    # ==========================================================================
    def build_tab3(self):
        card = self.create_card(self.tab3)
        self.create_card_header(
            card, "N일 전 날짜 계산", "특정 날짜로부터 며칠 전의 날짜를 계산합니다. (Enter로 바로 계산)"
        )

        form = tk.Frame(card, bg=COLORS["card"])
        form.pack(anchor="center", pady=2)
        self.t3_start_entry = self.create_calendar_entry(form, "시작일", 0)

        tk.Label(
            form, text="뺄 일수", bg=COLORS["card"], fg=COLORS["text"],
            font=(FONT_FAMILY, 9), anchor="e",
        ).grid(row=1, column=0, sticky="e", pady=5, padx=(0, 10))
        self.t3_entry = ttk.Entry(form, width=15, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.t3_entry.grid(row=1, column=1, sticky="w", pady=5, padx=(0, 6))
        tk.Label(
            form, text="일 전", bg=COLORS["card"], fg=COLORS["text_muted"],
            font=(FONT_FAMILY, 9),
        ).grid(row=1, column=2, sticky="w", pady=5)

        self.t3_include = tk.IntVar(value=0)
        self.t3_toggle, self._reset_t3_toggle = self._create_include_toggle(card, self.t3_include)

        btn_frame = tk.Frame(card, bg=COLORS["card"])
        btn_frame.pack(fill="x", pady=(6, 2))
        self.create_button(btn_frame, "날짜 계산하기", self.calc_tab3, "primary").pack(side="left", expand=True, fill="x", padx=(0, 6))
        self.create_button(btn_frame, "초기화", self.clear_tab3, "secondary").pack(side="left")

        self.t3_result, self.t3_sub, _ = self.create_result_box(self.tab3, "tab3")
        self.bind_enter([self.t3_start_entry, self.t3_entry], self.calc_tab3)

    def calc_tab3(self):
        try:
            start_date = self.get_valid_date(self.t3_start_entry, "시작일")
            raw_days = self.t3_entry.get().strip()
            if not raw_days:
                raise ValueError("'뺄 일수'를 입력해주세요.")
            try:
                days_int = int(raw_days)
            except ValueError:
                raise ValueError("'뺄 일수'에는 정수를 입력해주세요.")
            if days_int < 0:
                raise ValueError("'뺄 일수'는 0 이상의 정수를 입력해주세요.")
            offset = days_int - 1 if (self.t3_include.get() == 1 and days_int > 0) else days_int
            r = start_date - timedelta(days=offset)
            weekdays = ["월", "화", "수", "목", "금", "토", "일"]
            main_txt = f"{r.year}년 {r.month}월 {r.day}일 ({weekdays[r.weekday()]})"
            sub_txt = r.strftime("%Y-%m-%d")
            self.set_result("tab3", self.t3_result, self.t3_sub, main_txt, sub_txt, copy_text=sub_txt)
        except (ValueError, OverflowError) as e:
            messagebox.showerror("입력 오류", str(e))

    def clear_tab3(self):
        self.set_today(self.t3_start_entry)
        self.t3_entry.delete(0, tk.END)
        self._reset_t3_toggle()
        self.reset_result("tab3", self.t3_result, self.t3_sub)

    # ==========================================================================
    # 탭 1: 일반 계산기
    # ==========================================================================
    def build_tab4(self):
        self.calc_formula_var = tk.StringVar()
        self.calc_current_var = tk.StringVar(value="0")

        self.stored_value = None
        self.current_op = None
        self.is_new_input = True

        display_frame = tk.Frame(
            self.tab4, bg=COLORS["card"],
            highlightbackground=COLORS["border"], highlightcolor=COLORS["border"],
            highlightthickness=1, height=82,
        )
        display_frame.pack_propagate(False)
        display_frame.pack(fill="x", padx=10, pady=(6, 6))

        top_disp = tk.Frame(display_frame, bg=COLORS["card"])
        top_disp.pack(fill="x", padx=8, pady=(5, 0))

        self.btn_calc_copy = self.create_button(
            top_disp, "📋 복사", self.copy_calc_display, variant="ghost", padx=6, pady=1
        )
        self.btn_calc_copy.configure(font=(FONT_FAMILY, 8, "bold"))
        self.btn_calc_copy.pack(side="left")

        lbl_formula = tk.Label(
            top_disp, textvariable=self.calc_formula_var,
            font=(FONT_FAMILY, 9), fg=COLORS["text_muted"], bg=COLORS["card"], anchor="e",
        )
        lbl_formula.pack(side="right", fill="x", expand=True)

        self.lbl_main = tk.Label(
            display_frame, textvariable=self.calc_current_var,
            font=(FONT_FAMILY, 24, "bold"), fg=COLORS["text"], bg=COLORS["card"], anchor="e", padx=10,
        )
        self.lbl_main.pack(fill="x", side="bottom", pady=(0, 4))

        btn_frame = tk.Frame(self.tab4, bg=COLORS["bg"])
        btn_frame.pack(expand=True, fill="both", padx=8, pady=(0, 4))
        for i in range(4):
            btn_frame.columnconfigure(i, weight=1, uniform="col")
        for i in range(5):
            btn_frame.rowconfigure(i, weight=1, uniform="row")

        buttons = [
            ("CE", 0, 0), ("C", 0, 1), ("⌫", 0, 2), ("÷", 0, 3),
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("×", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("-", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("+", 3, 3),
            ("±", 4, 0), ("0", 4, 1), (".", 4, 2), ("=", 4, 3),
        ]

        for (text, row, col) in buttons:
            if text == "=":
                bg, hover, fg, border = COLORS["primary"], COLORS["primary_hover"], "#FFFFFF", COLORS["primary"]
                font_spec = (FONT_FAMILY, 13, "bold")
            elif text in ["÷", "×", "-", "+", "CE", "C", "⌫"]:
                bg, hover, fg, border = COLORS["calc_op"], COLORS["calc_op_hover"], COLORS["primary"], COLORS["primary_border"]
                font_spec = (FONT_FAMILY, 12, "bold")
            else:
                bg, hover, fg, border = COLORS["card"], COLORS["calc_num_hover"], COLORS["text"], COLORS["border"]
                font_spec = (FONT_FAMILY, 13, "bold")

            btn = tk.Button(
                btn_frame, text=text, font=font_spec, bg=bg, fg=fg,
                activebackground=hover, activeforeground=fg,
                bd=0, relief="flat", highlightbackground=border, highlightcolor=border,
                highlightthickness=1, cursor="hand2", command=lambda t=text: self.on_calc_click(t),
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
            add_hover(btn, bg, hover)

    def copy_calc_display(self):
        val = self.calc_current_var.get().strip()
        if not val or "오류" in val or "나눌" in val:
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(val)
        self.root.update()
        self.btn_calc_copy.configure(text="복사됨 ✓", fg=COLORS["success"])
        self.root.after(1200, lambda: self._safe_btn_text(self.btn_calc_copy, "📋 복사", COLORS["primary"]))

    def handle_keypress(self, event):
        if event.keysym == "Escape" and self.drawer_open:
            self.close_drawer()
            return "break"
        if self.current_mode != "basic" or self.tab_view.current_index != 0 or self.drawer_open:
            return
        char, keysym = event.char, event.keysym
        mapped = None
        if keysym in ["KP_0", "KP_1", "KP_2", "KP_3", "KP_4", "KP_5", "KP_6", "KP_7", "KP_8", "KP_9"]:
            mapped = keysym[-1]
        elif char in "0123456789":
            mapped = char
        elif keysym in ("KP_Add", "plus") or char == "+":
            mapped = "+"
        elif keysym in ("KP_Subtract", "minus") or char == "-":
            mapped = "-"
        elif keysym in ("KP_Multiply", "asterisk") or char == "*":
            mapped = "×"
        elif keysym in ("KP_Divide", "slash") or char == "/":
            mapped = "÷"
        elif keysym in ("KP_Decimal", "period") or char == ".":
            mapped = "."
        elif keysym in ("Return", "KP_Enter") or char == "=":
            mapped = "="
        elif keysym == "BackSpace":
            mapped = "⌫"
        elif keysym == "Escape" or (char and char.lower() == "c"):
            mapped = "C"
        if mapped:
            self.on_calc_click(mapped)
            return "break"

    def update_display(self, text):
        if len(text) > 13:
            self.lbl_main.config(font=(FONT_FAMILY, 16, "bold"))
        elif len(text) > 10:
            self.lbl_main.config(font=(FONT_FAMILY, 20, "bold"))
        else:
            self.lbl_main.config(font=(FONT_FAMILY, 24, "bold"))
        self.calc_current_var.set(text)

    def on_calc_click(self, char):
        current_text = self.calc_current_var.get()

        if char.isdigit():
            if self.is_new_input:
                if self.stored_value is None and self.current_op is None:
                    self.calc_formula_var.set("")
                self.update_display("0" if char == "0" else char)
                self.is_new_input = False
            else:
                if current_text == "0":
                    if char == "0":
                        return
                    self.update_display(char)
                else:
                    if len(current_text) < 15:
                        self.update_display(current_text + char)

        elif char == ".":
            if self.is_new_input:
                if self.stored_value is None and self.current_op is None:
                    self.calc_formula_var.set("")
                self.update_display("0.")
                self.is_new_input = False
            else:
                if "." not in current_text:
                    self.update_display(current_text + ".")

        elif char == "±":
            if current_text == "0" or "오류" in current_text or "나눌" in current_text:
                return
            self.update_display(current_text[1:] if current_text.startswith("-") else "-" + current_text)

        elif char == "⌫":
            if self.is_new_input or "오류" in current_text or "나눌" in current_text:
                return
            if len(current_text) == 1 or (len(current_text) == 2 and current_text.startswith("-")):
                self.update_display("0")
            else:
                self.update_display(current_text[:-1])

        elif char == "C":
            self.stored_value = None
            self.current_op = None
            self.calc_formula_var.set("")
            self.update_display("0")
            self.is_new_input = True

        elif char == "CE":
            self.update_display("0")
            if not self.current_op:
                self.calc_formula_var.set("")
            self.is_new_input = True

        elif char in ("÷", "×", "-", "+"):
            if "오류" in current_text or "나눌" in current_text:
                return
            if not self.is_new_input:
                if self.stored_value is not None and self.current_op:
                    result = self.do_calculation(self.stored_value, self.current_op, current_text)
                    if result == "오류":
                        return
                    formatted_res = self.format_result(result)
                    self.update_display(formatted_res)
                    self.stored_value = formatted_res
                else:
                    self.stored_value = current_text
            else:
                if self.stored_value is None:
                    self.stored_value = current_text

            self.current_op = char
            self.calc_formula_var.set(f"{self.stored_value} {char}")
            self.is_new_input = True

        elif char == "=":
            if "오류" in current_text or "나눌" in current_text:
                return
            if self.stored_value is not None and self.current_op:
                result = self.do_calculation(self.stored_value, self.current_op, current_text)
                if result == "오류":
                    return
                formatted_res = self.format_result(result)
                self.calc_formula_var.set(f"{self.stored_value} {self.current_op} {current_text} =")
                self.update_display(formatted_res)
                self.stored_value = None
                self.current_op = None
                self.is_new_input = True

    def do_calculation(self, v1_str, op, v2_str):
        try:
            v1, v2 = float(v1_str), float(v2_str)
            if op == "÷":
                if v2 == 0:
                    self.stored_value = None
                    self.current_op = None
                    self.is_new_input = True
                    curr_formula = self.calc_formula_var.get()
                    self.calc_formula_var.set(curr_formula + " " + v2_str + " =")
                    self.update_display("0으로 나눌 수 없습니다")
                    return "오류"
                return v1 / v2
            elif op == "×":
                return v1 * v2
            elif op == "-":
                return v1 - v2
            elif op == "+":
                return v1 + v2
        except Exception:
            self.update_display("입력 오류")
            return "오류"
        return 0

    def format_result(self, res):
        if isinstance(res, float):
            if res.is_integer():
                return str(int(res))
            formatted = str(round(res, 10))
            if "." in formatted:
                formatted = formatted.rstrip("0").rstrip(".")
            return formatted
        return str(res)

    # ==========================================================================
    # 탭 5: 의학 계산기 통합 모듈 (수직 Scroll Snap 전환)
    # ==========================================================================
    def build_tab5(self):
        selector_card = self.create_card(self.tab5, padx=10, pady=(6, 4), inner_pad=(10, 7))
        tk.Label(
            selector_card, text="계산기", bg=COLORS["card"], fg=COLORS["text"],
            font=(FONT_FAMILY, 9, "bold"),
        ).pack(side="left", padx=(0, 8))

        self.med_calc_names = [
            "Cockcroft-Gault (CrCl)",
            "CKD-EPI 2021 (Creatinine eGFR)",
            "Na 교정 속도 (Adrogué-Madias)",
            "스테로이드 변환 (Steroid)",
            "BMI & 체표면적(BSA)",
            "FENa (분획나트륨배설률)",
            "TTKG (경세관 칼륨 농도경사)",
        ]

        self.med_calc_var = tk.StringVar()
        self.med_calc_cb = ttk.Combobox(
            selector_card,
            textvariable=self.med_calc_var,
            state="readonly",
            font=(FONT_FAMILY, 9),
            style="Clean.TCombobox",
            width=26,
            values=self.med_calc_names,
        )
        self.med_calc_cb.current(0)
        self.med_calc_cb.pack(side="left", fill="x", expand=True)
        self.med_calc_cb.bind("<<ComboboxSelected>>", self.on_med_calc_change)

        self.med_container = tk.Frame(self.tab5, bg=COLORS["bg"])
        self.med_container.pack(expand=True, fill="both")

        self.med_frames = [tk.Frame(self.med_container, bg=COLORS["bg"]) for _ in self.med_calc_names]
        self.render_cockcroft_gault(self.med_frames[0])
        self.render_ckd_epi_2021(self.med_frames[1])
        self.render_na_correction(self.med_frames[2])
        self.render_steroid(self.med_frames[3])
        self.render_bmi(self.med_frames[4])
        self.render_fena(self.med_frames[5])
        self.render_ttkg(self.med_frames[6])

        self.med_current_idx = 0
        self._med_holder = [None]
        self._med_anim_outgoing = None
        self.med_frames[0].place(relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

    def on_med_calc_change(self, event=None):
        new_idx = self.med_calc_cb.current()
        if new_idx < 0:
            return
        self.switch_med_calc(new_idx)

    def switch_med_calc(self, new_idx):
        if new_idx == self.med_current_idx and self._med_holder[0] is None:
            return

        if self._med_holder[0] is not None:
            try:
                self.root.after_cancel(self._med_holder[0])
            except Exception:
                pass
            self._med_holder[0] = None
            if self._med_anim_outgoing is not None:
                self._med_anim_outgoing.place_forget()
                self._med_anim_outgoing = None
            self.med_frames[self.med_current_idx].place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

        old_idx = self.med_current_idx
        self.med_current_idx = new_idx
        old_frame = self.med_frames[old_idx]
        new_frame = self.med_frames[new_idx]

        if old_idx == new_idx:
            new_frame.place(relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
            return

        direction = 1 if new_idx > old_idx else -1
        self._med_anim_outgoing = old_frame

        vw = self.med_container.winfo_width()
        vh = self.med_container.winfo_height()
        use_px = vw > 20 and vh > 20

        if use_px:
            new_frame.place(x=0, y=direction * vh, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
        else:
            new_frame.place(relx=0.0, rely=float(direction), relwidth=1.0, relheight=1.0)
        new_frame.lift()
        self.med_container.update_idletasks()

        def on_frame(p):
            if use_px:
                old_frame.place(x=0, y=int(-direction * vh * p), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
                new_frame.place(x=0, y=int(direction * vh * (1.0 - p)), relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
            else:
                old_frame.place(relx=0.0, rely=-direction * p, relwidth=1.0, relheight=1.0)
                new_frame.place(relx=0.0, rely=direction * (1.0 - p), relwidth=1.0, relheight=1.0)

        def on_done():
            old_frame.place_forget()
            new_frame.place(x=0, y=0, relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
            self._med_anim_outgoing = None

        run_smooth_anim(self.root, 0.21, on_frame, on_done, ease_out_cubic, self._med_holder)

    def setup_unit_toggle(self, label_widget, entry_widget, current_unit_var, unit_list, conversion_dict):
        def toggle(event=None):
            old_unit = current_unit_var.get()
            next_idx = (unit_list.index(old_unit) + 1) % len(unit_list)
            new_unit = unit_list[next_idx]
            val_str = entry_widget.get().strip().replace(",", "")
            if val_str:
                try:
                    val = float(val_str)
                    base_val = val * conversion_dict[old_unit]
                    new_val = round(base_val / conversion_dict[new_unit], 2)
                    entry_widget.delete(0, tk.END)
                    entry_widget.insert(0, f"{int(new_val)}" if new_val.is_integer() else f"{new_val}")
                except ValueError:
                    pass
            current_unit_var.set(new_unit)
            label_widget.config(text=new_unit)

        label_widget.bind("<Button-1>", toggle)
        add_hover(label_widget, COLORS["primary_soft"], COLORS["primary_soft_hover"])

    def create_unit_badge(self, parent, text):
        return tk.Label(
            parent,
            text=text,
            bg=COLORS["primary_soft"],
            fg=COLORS["primary"],
            font=(FONT_FAMILY, 8, "bold"),
            cursor="hand2",
            padx=7,
            pady=2,
            highlightbackground=COLORS["primary_border"],
            highlightcolor=COLORS["primary_border"],
            highlightthickness=1,
        )

    # --------------------------------------------------------------------------
    # 1) Cockcroft-Gault (CrCl)
    # --------------------------------------------------------------------------
    def render_cockcroft_gault(self, parent):
        card = self.create_card(parent, padx=10, pady=(2, 6))
        self.create_card_header(
            card, "신사구체여과율 (Cockcroft-Gault)", "혈청 크레아티닌으로 크레아티닌 청소율(CrCl)을 추정합니다."
        )

        f = tk.Frame(card, bg=COLORS["card"])
        f.pack(anchor="center", pady=1)

        tk.Label(f, text="성별", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=0, column=0, sticky="e", pady=3, padx=(0, 10))
        self.cg_sex = tk.IntVar(value=1)
        sf = tk.Frame(f, bg=COLORS["card"])
        sf.grid(row=0, column=1, columnspan=2, sticky="w", pady=3)
        ttk.Radiobutton(sf, text="남성", variable=self.cg_sex, value=1, style="Card.TRadiobutton").pack(side="left", padx=(0, 14))
        ttk.Radiobutton(sf, text="여성", variable=self.cg_sex, value=0, style="Card.TRadiobutton").pack(side="left")

        tk.Label(f, text="나이", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=1, column=0, sticky="e", pady=3, padx=(0, 10))
        self.cg_age = ttk.Entry(f, width=13, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.cg_age.grid(row=1, column=1, sticky="w", pady=3)
        tk.Label(f, text="세", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 9)).grid(row=1, column=2, sticky="w", padx=(6, 0))

        tk.Label(f, text="체중", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=2, column=0, sticky="e", pady=3, padx=(0, 10))
        self.cg_weight = ttk.Entry(f, width=13, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.cg_weight.grid(row=2, column=1, sticky="w", pady=3)
        self.cg_wt_unit = tk.StringVar(value="kg")
        lw = self.create_unit_badge(f, "kg")
        lw.grid(row=2, column=2, sticky="w", padx=(6, 0))
        self.setup_unit_toggle(lw, self.cg_weight, self.cg_wt_unit, ["kg", "lbs"], self.unit_factors["weight"])

        tk.Label(f, text="크레아티닌 (Cr)", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=3, column=0, sticky="e", pady=3, padx=(0, 10))
        self.cg_cr = ttk.Entry(f, width=13, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.cg_cr.grid(row=3, column=1, sticky="w", pady=3)
        self.cg_cr_unit = tk.StringVar(value="mg/dL")
        lc = self.create_unit_badge(f, "mg/dL")
        lc.grid(row=3, column=2, sticky="w", padx=(6, 0))
        self.setup_unit_toggle(lc, self.cg_cr, self.cg_cr_unit, ["mg/dL", "umol/L"], self.unit_factors["cr"])

        btn_frame = tk.Frame(card, bg=COLORS["card"])
        btn_frame.pack(fill="x", pady=(8, 1))
        self.create_button(btn_frame, "계산하기", self.calc_cockcroft_gault, "primary").pack(side="left", expand=True, fill="x", padx=(0, 6))
        self.create_button(btn_frame, "초기화", self.clear_cockcroft_gault, "secondary").pack(side="left")

        self.cg_result, self.cg_sub, _ = self.create_result_box(parent, "cg")
        self.bind_enter([self.cg_age, self.cg_weight, self.cg_cr], self.calc_cockcroft_gault)

    def calc_cockcroft_gault(self):
        try:
            age = self.parse_number(self.cg_age, "나이", allow_zero=False, max_val=139)
            wt = self.parse_number(self.cg_weight, "체중", allow_zero=False) * self.unit_factors["weight"][self.cg_wt_unit.get()]
            cr = self.parse_number(self.cg_cr, "크레아티닌 (Cr)", allow_zero=False) * self.unit_factors["cr"][self.cg_cr_unit.get()]
            res = ((140.0 - age) * wt) / (72.0 * cr) * (0.85 if self.cg_sex.get() == 0 else 1.0)
            main_txt = f"CrCl: {res:.1f} mL/min"
            sub_txt = "여성 계수(×0.85) 적용" if self.cg_sex.get() == 0 else "남성 기준"
            self.set_result("cg", self.cg_result, self.cg_sub, main_txt, sub_txt, copy_text=main_txt)
        except ValueError as e:
            messagebox.showerror("입력 오류", str(e))

    def clear_cockcroft_gault(self):
        self.cg_sex.set(1)
        for entry in (self.cg_age, self.cg_weight, self.cg_cr):
            entry.delete(0, tk.END)
        self.reset_result("cg", self.cg_result, self.cg_sub)

    # --------------------------------------------------------------------------
    # 2) 2021 CKD-EPI Creatinine (eGFR)
    # --------------------------------------------------------------------------
    def render_ckd_epi_2021(self, parent):
        card = self.create_card(parent, padx=10, pady=(2, 6))
        self.create_card_header(
            card,
            "2021 CKD-EPI Creatinine (eGFR)",
            "인종 보정 없는 2021 표준 공식으로 eGFR과 KDIGO 병기를 추정합니다.",
        )

        f = tk.Frame(card, bg=COLORS["card"])
        f.pack(anchor="center", pady=1)

        tk.Label(f, text="성별", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=0, column=0, sticky="e", pady=4, padx=(0, 10))
        self.epi_sex = tk.IntVar(value=1)
        sf = tk.Frame(f, bg=COLORS["card"])
        sf.grid(row=0, column=1, columnspan=2, sticky="w", pady=4)
        ttk.Radiobutton(sf, text="남성", variable=self.epi_sex, value=1, style="Card.TRadiobutton").pack(side="left", padx=(0, 14))
        ttk.Radiobutton(sf, text="여성", variable=self.epi_sex, value=0, style="Card.TRadiobutton").pack(side="left")

        tk.Label(f, text="나이", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=1, column=0, sticky="e", pady=4, padx=(0, 10))
        self.epi_age = ttk.Entry(f, width=13, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.epi_age.grid(row=1, column=1, sticky="w", pady=4)
        tk.Label(f, text="세 (≥18)", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8)).grid(row=1, column=2, sticky="w", padx=(6, 0))

        tk.Label(f, text="크레아티닌 (Cr)", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=2, column=0, sticky="e", pady=4, padx=(0, 10))
        self.epi_cr = ttk.Entry(f, width=13, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.epi_cr.grid(row=2, column=1, sticky="w", pady=4)
        self.epi_cr_unit = tk.StringVar(value="mg/dL")
        lc = self.create_unit_badge(f, "mg/dL")
        lc.grid(row=2, column=2, sticky="w", padx=(6, 0))
        self.setup_unit_toggle(lc, self.epi_cr, self.epi_cr_unit, ["mg/dL", "umol/L"], self.unit_factors["cr"])

        btn_frame = tk.Frame(card, bg=COLORS["card"])
        btn_frame.pack(fill="x", pady=(8, 1))
        self.create_button(btn_frame, "계산하기", self.calc_ckd_epi_2021, "primary").pack(side="left", expand=True, fill="x", padx=(0, 6))
        self.create_button(btn_frame, "초기화", self.clear_ckd_epi_2021, "secondary").pack(side="left")

        self.epi_result, self.epi_sub, _ = self.create_result_box(parent, "ckd_epi")
        self.bind_enter([self.epi_age, self.epi_cr], self.calc_ckd_epi_2021)

    def calc_ckd_epi_2021(self):
        try:
            age = self.parse_number(self.epi_age, "나이", allow_zero=False, max_val=130)
            cr = self.parse_number(self.epi_cr, "크레아티닌 (Cr)", allow_zero=False) * self.unit_factors["cr"][self.epi_cr_unit.get()]
            is_female = self.epi_sex.get() == 0
            egfr = calculate_ckd_epi_2021(age, cr, is_female)
            stage_label, stage_color = get_kdigo_stage(egfr)

            main_txt = f"eGFR: {egfr:.1f} mL/min/1.73m²"
            sub_txt = f"KDIGO {stage_label}"
            if age < 18:
                sub_txt += "\n※ 18세 미만은 소아용 공식 권장"

            copy_txt = f"eGFR: {egfr:.1f} mL/min/1.73m² (2021 CKD-EPI, KDIGO {stage_label})"
            self.set_result("ckd_epi", self.epi_result, self.epi_sub, main_txt, sub_txt, copy_text=copy_txt, color=stage_color)
        except ValueError as e:
            messagebox.showerror("입력 오류", str(e))

    def clear_ckd_epi_2021(self):
        self.epi_sex.set(1)
        self.epi_age.delete(0, tk.END)
        self.epi_cr.delete(0, tk.END)
        self.reset_result("ckd_epi", self.epi_result, self.epi_sub)


    # --------------------------------------------------------------------------
    # 2-B) Na 교정 속도 (Adrogue-Madias, MDCalc #480)
    # --------------------------------------------------------------------------
    def render_na_correction(self, parent):
        card = self.create_card(parent, padx=10, pady=(2, 5), inner_pad=(12, 8))
        self.create_card_header(
            card, "Na 교정 속도 (Adrogué-Madias)", "저/고나트륨혈증 시 수액 종류별 권장 주입 속도를 계산합니다."
        )

        f = tk.Frame(card, bg=COLORS["card"])
        f.pack(anchor="center", pady=1)

        self.na_tbw_map = {
            "성인 남성 (0.6)": 0.6,
            "성인 여성 (0.5)": 0.5,
            "고령 남성 (0.5)": 0.5,
            "고령 여성 (0.45)": 0.45,
            "소아 (0.6)": 0.6,
        }
        self.na_fluid_map = {
            "3% NaCl (513 mEq/L)": 513.0,
            "0.9% NS (154 mEq/L)": 154.0,
            "Hartmann / LR (130 mEq/L)": 130.0,
            "0.45% NS (77 mEq/L)": 77.0,
            "0.225% NS (38.5 mEq/L)": 38.5,
            "5% DW (0 mEq/L)": 0.0,
        }

        tk.Label(f, text="환자군", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=0, column=0, sticky="e", pady=2, padx=(0, 8))
        self.na_group = ttk.Combobox(f, values=list(self.na_tbw_map.keys()), state="readonly", width=18, font=(FONT_FAMILY, 8), style="Clean.TCombobox")
        self.na_group.current(0)
        self.na_group.grid(row=0, column=1, columnspan=2, sticky="w", pady=2)

        tk.Label(f, text="체중", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=1, column=0, sticky="e", pady=2, padx=(0, 8))
        self.na_weight = ttk.Entry(f, width=12, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.na_weight.grid(row=1, column=1, sticky="w", pady=2)
        self.na_wt_u = tk.StringVar(value="kg")
        lw = self.create_unit_badge(f, "kg")
        lw.grid(row=1, column=2, sticky="w", padx=(6, 0))
        self.setup_unit_toggle(lw, self.na_weight, self.na_wt_u, ["kg", "lbs"], self.unit_factors["weight"])

        tk.Label(f, text="혈청 Na", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=2, column=0, sticky="e", pady=2, padx=(0, 8))
        self.na_serum = ttk.Entry(f, width=12, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.na_serum.grid(row=2, column=1, sticky="w", pady=2)
        tk.Label(f, text="mEq/L", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8)).grid(row=2, column=2, sticky="w", padx=(6, 0))

        tk.Label(f, text="주입 수액", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=3, column=0, sticky="e", pady=2, padx=(0, 8))
        self.na_fluid = ttk.Combobox(f, values=list(self.na_fluid_map.keys()), state="readonly", width=18, font=(FONT_FAMILY, 8), style="Clean.TCombobox")
        self.na_fluid.current(0)
        self.na_fluid.grid(row=3, column=1, columnspan=2, sticky="w", pady=2)

        tk.Label(f, text="목표 속도", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=4, column=0, sticky="e", pady=2, padx=(0, 8))
        self.na_target = ttk.Entry(f, width=12, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.na_target.insert(0, "0.5")
        self.na_target.grid(row=4, column=1, sticky="w", pady=2)
        tk.Label(f, text="mEq/L/hr", bg=COLORS["card"], fg=COLORS["text_muted"], font=(FONT_FAMILY, 8)).grid(row=4, column=2, sticky="w", padx=(6, 0))

        btn_frame = tk.Frame(card, bg=COLORS["card"])
        btn_frame.pack(fill="x", pady=(6, 1))
        self.create_button(btn_frame, "계산하기", self.calc_na_correction, "primary", pady=4).pack(side="left", expand=True, fill="x", padx=(0, 6))
        self.create_button(btn_frame, "초기화", self.clear_na_correction, "secondary", pady=4).pack(side="left")

        self.na_res, self.na_sub, _ = self.create_result_box(parent, "na_corr", pady=(2, 6))
        self.bind_enter([self.na_weight, self.na_serum, self.na_target], self.calc_na_correction)

    def calc_na_correction(self):
        try:
            wt = self.parse_number(self.na_weight, "체중", allow_zero=False) * self.unit_factors["weight"][self.na_wt_u.get()]
            s_na = self.parse_number(self.na_serum, "혈청 Na", allow_zero=False, min_val=80, max_val=200)
            target = self.parse_number(self.na_target, "목표 속도", allow_zero=False, max_val=5.0)
            tbw_factor = self.na_tbw_map[self.na_group.get()]
            inf_name = self.na_fluid.get()
            inf_na = self.na_fluid_map[inf_name]

            res = calculate_sodium_correction(wt, tbw_factor, s_na, inf_na, target)
            sign = "+" if res["delta_per_l"] > 0 else ""
            direction_warn = ""
            color = COLORS["primary"]

            if s_na < 135 and res["delta_per_l"] < 0:
                direction_warn = "\n⚠ 저나트륨혈증인데 Na를 더 낮추는 수액입니다!"
                color = COLORS["danger"]
            elif s_na > 145 and res["delta_per_l"] > 0:
                direction_warn = "\n⚠ 고나트륨혈증인데 Na를 더 높이는 수액입니다!"
                color = COLORS["danger"]
            elif res["change_24h"] > 8.0:
                direction_warn = f"\n⚠ 24시간 변화 {res['change_24h']:.1f} mEq/L (만성 시 ≤8 권장 · ODS 주의)"
                color = COLORS["warning"]

            main_txt = f"권장 속도: {res['rate_ml_hr']:.1f} mL/hr"
            sub_txt = f"1L당 ΔNa: {sign}{res['delta_per_l']:.2f} mEq/L · TBW {res['tbw']:.1f}L{direction_warn}"
            copy_txt = f"{inf_name} {res['rate_ml_hr']:.1f} mL/hr (목표 {target:g} mEq/L/hr, 1L당 ΔNa {sign}{res['delta_per_l']:.2f})"
            self.set_result("na_corr", self.na_res, self.na_sub, main_txt, sub_txt, copy_text=copy_txt, color=color)
        except ValueError as e:
            messagebox.showerror("입력 오류", str(e))

    def clear_na_correction(self):
        self.na_group.current(0)
        self.na_fluid.current(0)
        self.na_weight.delete(0, tk.END)
        self.na_serum.delete(0, tk.END)
        self.na_target.delete(0, tk.END)
        self.na_target.insert(0, "0.5")
        self.reset_result("na_corr", self.na_res, self.na_sub)

    # --------------------------------------------------------------------------
    # 3) 스테로이드 변환
    # --------------------------------------------------------------------------
    def render_steroid(self, parent):
        card = self.create_card(parent, padx=10, pady=(2, 6))
        self.create_card_header(
            card, "스테로이드 등가 용량 변환", "스테로이드 약물 간의 항염증 등가 용량을 계산합니다."
        )

        f = tk.Frame(card, bg=COLORS["card"])
        f.pack(anchor="center", pady=1)
        s_list = ["Prednisone", "Methylprednisolone", "Hydrocortisone", "Dexamethasone", "Triamcinolone"]

        tk.Label(f, text="기준 약물", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=0, column=0, sticky="e", pady=4, padx=(0, 10))
        self.st_from = ttk.Combobox(f, values=s_list, state="readonly", width=19, font=(FONT_FAMILY, 9), style="Clean.TCombobox")
        self.st_from.current(0)
        self.st_from.grid(row=0, column=1, sticky="w", pady=4)

        tk.Label(f, text="용량 (mg)", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=1, column=0, sticky="e", pady=4, padx=(0, 10))
        self.st_dose = ttk.Entry(f, width=14, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.st_dose.grid(row=1, column=1, sticky="w", pady=4)

        tk.Label(f, text="변환 약물", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=2, column=0, sticky="e", pady=4, padx=(0, 10))
        self.st_to = ttk.Combobox(f, values=s_list, state="readonly", width=19, font=(FONT_FAMILY, 9), style="Clean.TCombobox")
        self.st_to.current(1)
        self.st_to.grid(row=2, column=1, sticky="w", pady=4)

        btn_frame = tk.Frame(card, bg=COLORS["card"])
        btn_frame.pack(fill="x", pady=(8, 1))
        self.create_button(btn_frame, "계산하기", self.calc_steroid, "primary").pack(side="left", expand=True, fill="x", padx=(0, 6))
        self.create_button(btn_frame, "초기화", self.clear_steroid, "secondary").pack(side="left")

        self.st_result, self.st_sub, _ = self.create_result_box(parent, "steroid")
        self.bind_enter([self.st_dose], self.calc_steroid)

    def calc_steroid(self):
        eq = {
            "Prednisone": 5.0,
            "Methylprednisolone": 4.0,
            "Hydrocortisone": 20.0,
            "Dexamethasone": 0.75,
            "Triamcinolone": 4.0,
        }
        try:
            d = self.parse_number(self.st_dose, "용량 (mg)", allow_zero=False)
            from_drug, to_drug = self.st_from.get(), self.st_to.get()
            res = round((d / eq[from_drug]) * eq[to_drug], 2)
            res_str = str(int(res)) if res.is_integer() else str(res)
            main_txt = f"{res_str} mg ({to_drug})"
            sub_txt = f"{from_drug} {d:g} mg 기준"
            self.set_result("steroid", self.st_result, self.st_sub, main_txt, sub_txt, copy_text=main_txt, color=COLORS["purple"])
        except ValueError as e:
            messagebox.showerror("입력 오류", str(e))

    def clear_steroid(self):
        self.st_from.current(0)
        self.st_to.current(1)
        self.st_dose.delete(0, tk.END)
        self.reset_result("steroid", self.st_result, self.st_sub)

    # --------------------------------------------------------------------------
    # 4) BMI & BSA
    # --------------------------------------------------------------------------
    def render_bmi(self, parent):
        card = self.create_card(parent, padx=10, pady=(2, 6))
        self.create_card_header(
            card, "BMI 및 체표면적 (BSA)", "체질량지수(BMI)와 Mosteller 체표면적(BSA)을 동시에 계산합니다."
        )

        f = tk.Frame(card, bg=COLORS["card"])
        f.pack(anchor="center", pady=1)

        tk.Label(f, text="키", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=0, column=0, sticky="e", pady=4, padx=(0, 10))
        self.bmi_h = ttk.Entry(f, width=14, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.bmi_h.grid(row=0, column=1, sticky="w", pady=4)
        self.bmi_hu = tk.StringVar(value="cm")
        lh = self.create_unit_badge(f, "cm")
        lh.grid(row=0, column=2, sticky="w", padx=(6, 0))
        self.setup_unit_toggle(lh, self.bmi_h, self.bmi_hu, ["cm", "m", "in"], self.unit_factors["height"])

        tk.Label(f, text="체중", bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=1, column=0, sticky="e", pady=4, padx=(0, 10))
        self.bmi_w = ttk.Entry(f, width=14, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.bmi_w.grid(row=1, column=1, sticky="w", pady=4)
        self.bmi_wu = tk.StringVar(value="kg")
        lw = self.create_unit_badge(f, "kg")
        lw.grid(row=1, column=2, sticky="w", padx=(6, 0))
        self.setup_unit_toggle(lw, self.bmi_w, self.bmi_wu, ["kg", "lbs"], self.unit_factors["weight"])

        btn_frame = tk.Frame(card, bg=COLORS["card"])
        btn_frame.pack(fill="x", pady=(8, 1))
        self.create_button(btn_frame, "계산하기", self.calc_bmi, "primary").pack(side="left", expand=True, fill="x", padx=(0, 6))
        self.create_button(btn_frame, "초기화", self.clear_bmi, "secondary").pack(side="left")

        self.bmi_res, self.bmi_sub, _ = self.create_result_box(parent, "bmi")
        self.bind_enter([self.bmi_h, self.bmi_w], self.calc_bmi)

    def calc_bmi(self):
        try:
            h_cm = self.parse_number(self.bmi_h, "키", allow_zero=False) * self.unit_factors["height"][self.bmi_hu.get()]
            w_kg = self.parse_number(self.bmi_w, "체중", allow_zero=False) * self.unit_factors["weight"][self.bmi_wu.get()]
            bmi = w_kg / ((h_cm / 100.0) ** 2)
            bsa = ((h_cm * w_kg) / 3600.0) ** 0.5
            main_txt = f"BMI: {bmi:.1f} kg/m²  |  BSA: {bsa:.2f} m²"
            sub_txt = f"키 {h_cm:.1f} cm · 체중 {w_kg:.1f} kg (Mosteller)"
            copy_txt = f"BMI: {bmi:.1f} kg/m², BSA: {bsa:.2f} m²"
            self.set_result("bmi", self.bmi_res, self.bmi_sub, main_txt, sub_txt, copy_text=copy_txt, color=COLORS["success"])
        except ValueError as e:
            messagebox.showerror("입력 오류", str(e))

    def clear_bmi(self):
        self.bmi_h.delete(0, tk.END)
        self.bmi_w.delete(0, tk.END)
        self.reset_result("bmi", self.bmi_res, self.bmi_sub)

    # --------------------------------------------------------------------------
    # 5) FENa
    # --------------------------------------------------------------------------
    def render_fena(self, parent):
        card = self.create_card(parent, padx=10, pady=(2, 6))
        self.create_card_header(
            card, "FENa (분획나트륨배설률)", "급성 신손상(AKI)의 신전성/신성 감별진단에 사용합니다."
        )

        f = tk.Frame(card, bg=COLORS["card"])
        f.pack(anchor="center", pady=1)

        self.fena_sna = ttk.Entry(f, width=13, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.fena_scr = ttk.Entry(f, width=13, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.fena_una = ttk.Entry(f, width=13, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.fena_ucr = ttk.Entry(f, width=13, font=(FONT_FAMILY, 9), style="Clean.TEntry")

        self.f_sna_u = tk.StringVar(value="mEq/L")
        self.f_scr_u = tk.StringVar(value="mg/dL")
        self.f_una_u = tk.StringVar(value="mEq/L")
        self.f_ucr_u = tk.StringVar(value="mg/dL")

        fields = [
            ("혈청 Na", self.fena_sna, self.f_sna_u, ["mEq/L", "mmol/L"], "na"),
            ("혈청 Cr", self.fena_scr, self.f_scr_u, ["mg/dL", "umol/L"], "cr"),
            ("요 Na", self.fena_una, self.f_una_u, ["mEq/L", "mmol/L"], "na"),
            ("요 Cr", self.fena_ucr, self.f_ucr_u, ["mg/dL", "umol/L"], "cr"),
        ]
        for i, (label, entry, var, u_list, u_type) in enumerate(fields):
            tk.Label(f, text=label, bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=i, column=0, sticky="e", pady=3, padx=(0, 10))
            entry.grid(row=i, column=1, sticky="w", pady=3)
            badge = self.create_unit_badge(f, var.get())
            badge.grid(row=i, column=2, sticky="w", padx=(6, 0))
            self.setup_unit_toggle(badge, entry, var, u_list, self.unit_factors[u_type])

        btn_frame = tk.Frame(card, bg=COLORS["card"])
        btn_frame.pack(fill="x", pady=(8, 1))
        self.create_button(btn_frame, "계산하기", self.calc_fena, "primary").pack(side="left", expand=True, fill="x", padx=(0, 6))
        self.create_button(btn_frame, "초기화", self.clear_fena, "secondary").pack(side="left")

        self.fena_res, self.fena_sub, _ = self.create_result_box(parent, "fena")
        self.bind_enter([self.fena_sna, self.fena_scr, self.fena_una, self.fena_ucr], self.calc_fena)

    def calc_fena(self):
        try:
            sna = self.parse_number(self.fena_sna, "혈청 Na", allow_zero=False) * self.unit_factors["na"][self.f_sna_u.get()]
            scr = self.parse_number(self.fena_scr, "혈청 Cr", allow_zero=False) * self.unit_factors["cr"][self.f_scr_u.get()]
            una = self.parse_number(self.fena_una, "요 Na", allow_zero=True) * self.unit_factors["na"][self.f_una_u.get()]
            ucr = self.parse_number(self.fena_ucr, "요 Cr", allow_zero=False) * self.unit_factors["cr"][self.f_ucr_u.get()]

            val = 100.0 * (scr * una) / (sna * ucr)
            if val < 1.0:
                interp, color = "Prerenal (< 1%)", COLORS["primary"]
            elif val > 2.0:
                interp, color = "Intrinsic (> 2%)", COLORS["danger"]
            else:
                interp, color = "Indeterminate (1~2%)", COLORS["warning"]

            main_txt = f"FENa: {val:.2f} %"
            copy_txt = f"FENa: {val:.2f}% ({interp})"
            self.set_result("fena", self.fena_res, self.fena_sub, main_txt, interp, copy_text=copy_txt, color=color)
        except ValueError as e:
            messagebox.showerror("입력 오류", str(e))

    def clear_fena(self):
        for entry in (self.fena_sna, self.fena_scr, self.fena_una, self.fena_ucr):
            entry.delete(0, tk.END)
        self.reset_result("fena", self.fena_res, self.fena_sub)

    # --------------------------------------------------------------------------
    # 6) TTKG
    # --------------------------------------------------------------------------
    def render_ttkg(self, parent):
        card = self.create_card(parent, padx=10, pady=(2, 6))
        self.create_card_header(
            card, "TTKG (경세관 칼륨 농도경사)", "신장의 칼륨 보존 및 배출 반응을 평가합니다."
        )

        f = tk.Frame(card, bg=COLORS["card"])
        f.pack(anchor="center", pady=1)

        self.tt_uk = ttk.Entry(f, width=13, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.tt_sk = ttk.Entry(f, width=13, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.tt_uo = ttk.Entry(f, width=13, font=(FONT_FAMILY, 9), style="Clean.TEntry")
        self.tt_so = ttk.Entry(f, width=13, font=(FONT_FAMILY, 9), style="Clean.TEntry")

        self.t_uk_u = tk.StringVar(value="mEq/L")
        self.t_sk_u = tk.StringVar(value="mmol/L")
        self.t_uo_u = tk.StringVar(value="mOsm/kg")
        self.t_so_u = tk.StringVar(value="mOsm/kg")

        fields = [
            ("요 K", self.tt_uk, self.t_uk_u, ["mEq/L", "mmol/L"], "k"),
            ("혈청 K", self.tt_sk, self.t_sk_u, ["mmol/L", "mEq/L"], "k"),
            ("요 Osm", self.tt_uo, self.t_uo_u, ["mOsm/kg", "mmol/kg"], "osm"),
            ("혈청 Osm", self.tt_so, self.t_so_u, ["mOsm/kg", "mmol/kg"], "osm"),
        ]
        for i, (label, entry, var, u_list, u_type) in enumerate(fields):
            tk.Label(f, text=label, bg=COLORS["card"], fg=COLORS["text"], font=(FONT_FAMILY, 9), anchor="e").grid(row=i, column=0, sticky="e", pady=3, padx=(0, 10))
            entry.grid(row=i, column=1, sticky="w", pady=3)
            badge = self.create_unit_badge(f, var.get())
            badge.grid(row=i, column=2, sticky="w", padx=(6, 0))
            self.setup_unit_toggle(badge, entry, var, u_list, self.unit_factors[u_type])

        btn_frame = tk.Frame(card, bg=COLORS["card"])
        btn_frame.pack(fill="x", pady=(8, 1))
        self.create_button(btn_frame, "계산하기", self.calc_ttkg, "primary").pack(side="left", expand=True, fill="x", padx=(0, 6))
        self.create_button(btn_frame, "초기화", self.clear_ttkg, "secondary").pack(side="left")

        self.tt_res, self.tt_sub, _ = self.create_result_box(parent, "ttkg")
        self.bind_enter([self.tt_uk, self.tt_sk, self.tt_uo, self.tt_so], self.calc_ttkg)

    def calc_ttkg(self):
        try:
            uk = self.parse_number(self.tt_uk, "요 K", allow_zero=True) * self.unit_factors["k"][self.t_uk_u.get()]
            sk = self.parse_number(self.tt_sk, "혈청 K", allow_zero=False) * self.unit_factors["k"][self.t_sk_u.get()]
            uo = self.parse_number(self.tt_uo, "요 Osm", allow_zero=False) * self.unit_factors["osm"][self.t_uo_u.get()]
            so = self.parse_number(self.tt_so, "혈청 Osm", allow_zero=False) * self.unit_factors["osm"][self.t_so_u.get()]

            val = (uk * so) / (sk * uo)
            main_txt = f"TTKG: {val:.2f}"
            if uo < so:
                sub_txt = "※ 주의: 요 Osm < 혈청 Osm (해석 신뢰도 낮음)"
                color = COLORS["warning"]
            else:
                sub_txt = "요 Osm ≥ 혈청 Osm 조건 충족"
                color = COLORS["primary"]
            self.set_result("ttkg", self.tt_res, self.tt_sub, main_txt, sub_txt, copy_text=main_txt, color=color)
        except ValueError as e:
            messagebox.showerror("입력 오류", str(e))

    def clear_ttkg(self):
        for entry in (self.tt_uk, self.tt_sk, self.tt_uo, self.tt_so):
            entry.delete(0, tk.END)
        self.reset_result("ttkg", self.tt_res, self.tt_sub)


if __name__ == "__main__":
    root = tk.Tk()
    app = DateCalculatorApp(root)
    root.mainloop()