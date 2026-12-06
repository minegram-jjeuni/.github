# Minegram Brand Assets

| 파일 | 용도 |
| --- | --- |
| `minegram-logo.svg/.png` | 투명 배경 로고 (512×512) |
| `minegram-avatar.svg/.png` | 조직·SNS 프로필용 배경 포함 로고 |
| `banner-org.*` | 조직 프로필 배너 (1280×400) |
| `banner-org-animated.svg` | 움직이는 조직 배너 (SVG SMIL 애니메이션) |
| `banner-frontend.*` / `banner-backend.*` | 각 저장소 README 배너 |
| `social-frontend.*` / `social-backend.*` | 저장소 Social preview (1280×640) |

## 컬러

| 이름 | HEX |
| --- | --- |
| Grass | `#62C23F` / `#4CAE3B` / `#3A8A2B` |
| Dirt | `#8C5A2E` / `#6B4322` |
| Cream (M) | `#FFF2C6` |
| Outline | `#1C130B` |
| Night sky | `#101826` → `#2C4A5E` |

## 다시 만들기

```bash
python3 generate.py .                       # SVG 생성 (외부 의존성 없음)
for f in *.svg; do rsvg-convert "$f" -o "${f%.svg}.png"; done
```
