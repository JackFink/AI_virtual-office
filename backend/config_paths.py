"""
설정 및 데이터 폴더 경로 구조화 모듈 (Directory Structure Manager)
- config/cli/          : AI CLI 로그인 슬롯(cli_slots.json), 실행 경로(cli_paths.json), 역할 배정(role_settings.json)
- config/cli/login_scripts/ : 원클릭 CLI 로그인 도우미 스크립트(login_helper_*.cmd)
- config/characters/   : 캐릭터 시뮬레이터 코디·페르소나·스킬 설정(character_configs.json)
- deliverables/        : 5단계 파이프라인 미션 산출물 리포트(.md) 및 생성된 프로젝트 폴더(*_project/)
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"

# [1] AI CLI 로그인 · 슬롯 · 역할 · 실행경로 전용 폴더 (config/cli/)
CLI_CONFIG_DIR = ROOT / "config" / "cli"
LOGIN_SCRIPTS_DIR = CLI_CONFIG_DIR / "login_scripts"
ROLE_SETTINGS_PATH = CLI_CONFIG_DIR / "role_settings.json"
ROLE_SETTINGS_SAMPLE_PATH = CLI_CONFIG_DIR / "role_settings.sample.json"
CLI_PATHS_FILE = CLI_CONFIG_DIR / "cli_paths.json"
CLI_PATHS_SAMPLE_FILE = CLI_CONFIG_DIR / "cli_paths.sample.json"
CLI_SLOTS_FILE = CLI_CONFIG_DIR / "cli_slots.json"
CLI_SLOTS_SAMPLE_FILE = CLI_CONFIG_DIR / "cli_slots.sample.json"
WORKSPACE_SETTINGS_FILE = CLI_CONFIG_DIR / "workspace_settings.json"
WORKSPACE_SETTINGS_SAMPLE_FILE = CLI_CONFIG_DIR / "workspace_settings.sample.json"
GDRIVE_OAUTH_CLIENT_FILE = CLI_CONFIG_DIR / "gdrive_oauth_client.json"
GDRIVE_OAUTH_CLIENT_SAMPLE_FILE = CLI_CONFIG_DIR / "gdrive_oauth_client.sample.json"
GDRIVE_TOKEN_FILE = CLI_CONFIG_DIR / "gdrive_token.json"
BLOGGER_OAUTH_CLIENT_FILE = CLI_CONFIG_DIR / "blogger_oauth_client.json"
BLOGGER_OAUTH_CLIENT_SAMPLE_FILE = CLI_CONFIG_DIR / "blogger_oauth_client.sample.json"
BLOGGER_TOKEN_FILE = CLI_CONFIG_DIR / "blogger_token.json"
GITHUB_CONFIG_FILE = CLI_CONFIG_DIR / "github_config.json"
FIGMA_CONFIG_FILE = CLI_CONFIG_DIR / "figma_config.json"
DESIGN_CATALOG_CONFIG_FILE = CLI_CONFIG_DIR / "design_catalog_config.json"
KB_CONFIG_FILE = CLI_CONFIG_DIR / "knowledge_base_config.json"
REA_CONFIG_FILE = CLI_CONFIG_DIR / "rea_config.json"
TEAMS_CONFIG_FILE = CLI_CONFIG_DIR / "teams.json"
TEAMS_CONFIG_SAMPLE_FILE = CLI_CONFIG_DIR / "teams.sample.json"
PART_ROLES_FILE = CLI_CONFIG_DIR / "part_roles.json"
VOICE_SETTINGS_FILE = CLI_CONFIG_DIR / "voice_settings.json"
BOT_CHANNELS_FILE = CLI_CONFIG_DIR / "bot_channels.json"
LOCAL_LLM_CONFIG_FILE = CLI_CONFIG_DIR / "local_llm_config.json"
NAVER_BLOG_CONFIG_FILE = CLI_CONFIG_DIR / "naver_blog_config.json"
SNS_CHANNELS_CONFIG_FILE = CLI_CONFIG_DIR / "sns_channels_config.json"

# [2] 캐릭터 시뮬레이터 코디 · 페르소나 · 스킬 전용 폴더 (config/characters/)
CHAR_CONFIG_DIR = ROOT / "config" / "characters"
CHARACTER_CONFIGS_FILE = CHAR_CONFIG_DIR / "character_configs.json"
CHARACTER_CONFIGS_SAMPLE_FILE = CHAR_CONFIG_DIR / "character_configs.sample.json"

# [3] 아바타 파츠, 런타임 체크포인트 및 산출물 폴더
PARTS_DIR = ROOT / "avatar" / "data" / "parts"
DELIVERABLES_DIR = ROOT / "deliverables"
DESIGN_CATALOG_DIR = ROOT / "design-catalog"
KNOWLEDGE_DIR = ROOT / "knowledge"
TOOLS_DIR = ROOT / "tools"
REA_NODE_EXE = TOOLS_DIR / "node" / "node.exe"
REA_DIR = TOOLS_DIR / "rea"
BOTS_DIR = ROOT / "config" / "bots"
BOT_ROUTINES_DIR = BOTS_DIR / "routines"
BOT_SCHEDULES_FILE = BOTS_DIR / "schedules.json"
BOT_APPROVALS_FILE = BOTS_DIR / "approvals.json"
RUNTIME_STATE_DIR = ROOT / "config" / "runtime"
ORCHESTRATOR_STATE_FILE = RUNTIME_STATE_DIR / "orchestrator_state.json"
FIGMA_CACHE_DIR = RUNTIME_STATE_DIR / "figma_cache"
REA_CACHE_DIR = RUNTIME_STATE_DIR / "rea_cache"
BOT_PROFILES_DIR = RUNTIME_STATE_DIR / "bot_profiles"
VOICE_MODELS_DIR = ROOT / "models" / "voice"
VOICE_CACHE_DIR = RUNTIME_STATE_DIR / "voice_cache"


def ensure_config_directories() -> None:
    """필요한 설정 폴더를 자동 생성하고, 설정 파일이 없을 경우 .sample.json 샘플 파일에서 자동 초기화합니다."""
    import shutil
    CLI_CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    LOGIN_SCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
    CHAR_CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    DELIVERABLES_DIR.mkdir(parents=True, exist_ok=True)
    DESIGN_CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    KNOWLEDGE_DIR.mkdir(parents=True, exist_ok=True)
    BOTS_DIR.mkdir(parents=True, exist_ok=True)
    BOT_ROUTINES_DIR.mkdir(parents=True, exist_ok=True)
    RUNTIME_STATE_DIR.mkdir(parents=True, exist_ok=True)
    FIGMA_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    REA_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    BOT_PROFILES_DIR.mkdir(parents=True, exist_ok=True)
    VOICE_MODELS_DIR.mkdir(parents=True, exist_ok=True)
    VOICE_CACHE_DIR.mkdir(parents=True, exist_ok=True)

    for target, sample in (
        (ROLE_SETTINGS_PATH, ROLE_SETTINGS_SAMPLE_PATH),
        (CLI_SLOTS_FILE, CLI_SLOTS_SAMPLE_FILE),
        (CHARACTER_CONFIGS_FILE, CHARACTER_CONFIGS_SAMPLE_FILE),
        (WORKSPACE_SETTINGS_FILE, WORKSPACE_SETTINGS_SAMPLE_FILE),
        (TEAMS_CONFIG_FILE, TEAMS_CONFIG_SAMPLE_FILE),
    ):
        if not target.exists() and sample.exists():
            try:
                shutil.copyfile(sample, target)
            except OSError:
                pass
