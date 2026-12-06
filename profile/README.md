<div align="center">

<a href="https://minegram.store"><img src="https://raw.githubusercontent.com/minegram-jjeuni/.github/main/brand/banner-org-animated.svg" alt="Minegram" width="100%" /></a>

<br />

**마인크래프트 유저가 모여 글을 쓰고, 캐릭터를 꾸미고, 친구와 대화하는 커뮤니티 플랫폼**

<a href="https://minegram.store"><img src="https://img.shields.io/badge/%F0%9F%8C%90_%EC%84%9C%EB%B9%84%EC%8A%A4_%EB%B0%94%EB%A1%9C%EA%B0%80%EA%B8%B0-minegram.store-4CAE3B?style=for-the-badge" alt="minegram.store" /></a>

<br />

<img src="https://img.shields.io/badge/React-18-61DAFB?style=flat-square&logo=react&logoColor=white" />
<img src="https://img.shields.io/badge/TypeScript-5.7-3178C6?style=flat-square&logo=typescript&logoColor=white" />
<img src="https://img.shields.io/badge/Vite-6-646CFF?style=flat-square&logo=vite&logoColor=white" />
<img src="https://img.shields.io/badge/Tailwind_CSS-4-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white" />
<br />
<img src="https://img.shields.io/badge/Java-21-ED8B00?style=flat-square&logo=openjdk&logoColor=white" />
<img src="https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white" />
<img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" />
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" />
<img src="https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white" />

</div>

---

## ⛏️ What we build

| | 기능 | 설명 |
| :---: | --- | --- |
| 📜 | **커뮤니티 게시판** | 자유·서버 홍보 등 게시판, 댓글·좋아요·북마크 |
| 🧑‍🎨 | **캐릭터 꾸미기** | 외형·색상 커스터마이즈, 스킨 업로드, 2D·3D 미리보기 |
| 🏠 | **마이홈** | 다이어리·방명록·사진첩, 미니룸 |
| 💬 | **DM** | WebSocket 기반 실시간 1:1 대화 |
| 🧭 | **INFO · 가이드** | 게임 정보 Wiki와 뉴비 가이드 |
| 🧪 | **마인크래프트 MBTI** | 5문항 진단과 결과 공유 |

## 🧱 Repositories

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/minegram-jjeuni/frontend"><img src="https://raw.githubusercontent.com/minegram-jjeuni/.github/main/brand/banner-frontend.png" alt="frontend" /></a>
      <h3><a href="https://github.com/minegram-jjeuni/frontend">frontend</a></h3>
      React · TypeScript · Vite · Tailwind CSS<br />
      화면, 상태 관리, API 연동, 3D 캐릭터 뷰어
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/minegram-jjeuni/api-server"><img src="https://raw.githubusercontent.com/minegram-jjeuni/.github/main/brand/banner-backend.png" alt="api-server" /></a>
      <h3><a href="https://github.com/minegram-jjeuni/api-server">api-server</a></h3>
      Java 21 · Spring Boot · Gradle 멀티모듈 · 헥사고날<br />
      main-app(모듈러 모놀리스) + messaging-app(DM)
    </td>
  </tr>
</table>

## 🗺️ Architecture

```mermaid
flowchart LR
    U([🎮 Player]) --> CF[CloudFront + S3<br/>frontend]
    CF -->|REST| MAIN[main-app<br/>Spring Boot]
    CF -->|REST · WebSocket| MSG[messaging-app<br/>DM]
    MAIN --> DB[(PostgreSQL)]
    MSG --> DB
```

## 👥 팀원 소개 (Team Members)

<table>
  <tr>
    <th width="50%" align="center"><a href="https://github.com/galgalrobot">권준희</a></th>
    <th width="50%" align="center"><a href="https://github.com/jeun66">jeun66</a></th>
  </tr>
  <tr>
    <td align="center"><img src="./team/galgalrobot-v3.jpg" width="100%" alt="권준희" /></td>
    <td align="center"><img src="https://github.com/jeun66.png?size=480" width="100%" alt="jeun66" /></td>
  </tr>
  <tr>
    <td align="center"><b>Full-stack · Infra</b></td>
    <td align="center"><b>Full-stack</b></td>
  </tr>
  <tr>
    <td align="center">프로젝트 초기 구성, 로그인·메인·마이홈·정보게시판·스킨 제작 화면, 다크 테마, 소셜 로그인·게스트 승계·JWT, DM 메시지·알림, MBTI 카카오톡 공유, S3·CloudFront 배포 CI 구현</td>
    <td align="center">관리자 페이지(프론트·백엔드), Wiki 크롤링·편집, 게시판 개선, 운영 Docker·S3 저장·ECR 이미지 배포 구현</td>
  </tr>
</table>

<div align="center">
<br />
<img src="https://raw.githubusercontent.com/minegram-jjeuni/.github/main/brand/minegram-logo.png" width="72" alt="" />
<br />
<sub>Minegram은 Mojang·Microsoft와 무관한 팬 커뮤니티 프로젝트입니다.</sub>
</div>
