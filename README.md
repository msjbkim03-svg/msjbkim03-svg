<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/banner-dark.svg">
  <img src="images/banner-light.svg" width="100%" alt="김민승, 풀스택 개발자">
</picture>

**포트폴리오**: [kimminseung03.github.io](https://kimminseung03.github.io)<br>
**운영 중인 서비스**: [nextlife.now](https://www.nextlife.now)

로그인, 실시간 채팅, 결제 기능을 화면부터 서버까지 만들었습니다. 금액과 권한은 서버에서 다시 확인하고, 만든 뒤에도 문제를 찾아 고칩니다.

## 프로젝트

| 프로젝트 | 맡은 일 | 저장소 |
|---|---|---|
| **환승인생** (2차, 3명)<br>국가 통계 기반 인생 시뮬레이션 웹 서비스 | 요구사항 43개 중 21개의 서버와 화면<br>한국정보교육원 프로젝트 최우수상 | [서버](https://github.com/msjbkim03-svg/lifeproject-backend) / [화면](https://github.com/msjbkim03-svg/lifeproject-frontend) |
| **환승인생 v3** (고도화, 개인) | 로그인 토큰과 채팅을 Redis 기반으로 다시 설계<br>JUnit 테스트 32개 작성 | [서버](https://github.com/msjbkim03-svg/lifeproject-backend-v3) / [화면](https://github.com/msjbkim03-svg/lifeproject-frontend-v3) |
| **환승인생 상용화 버전** (팀) | v3를 실제 서비스에 반영하고 보안 보강<br>JUnit 테스트 47개로 확대 | [서버](https://github.com/msjbkim03-svg/nextlife-backend) / [화면](https://github.com/msjbkim03-svg/nextlife-frontend) |
| **GOTT** (1차, 4명)<br>국내 여행 숙소 예약 사이트 | 결제, 여행 플래너, 마이페이지 | [저장소](https://github.com/msjbkim03-svg/GOTT) |

## 해결한 문제

- **훔친 토큰 재사용**: Refresh 토큰을 한 번 쓰면 교체하고, 이미 쓴 토큰이 뒤늦게 다시 오면 훔친 것으로 보고 그 회원의 토큰을 모두 지웁니다. ([v3](https://github.com/msjbkim03-svg/lifeproject-backend-v3#문제와-해결))
- **서버를 늘리면 갈라지는 채팅**: 접속자 명단을 Redis로 옮기고, 서버 두 대 상황을 테스트로 확인했습니다. ([v3](https://github.com/msjbkim03-svg/lifeproject-backend-v3#채팅-구조))
- **모두 같게 찍히는 IP**: nginx 뒤에서 어긋나던 로그인 실패 제한을 프록시 헤더 설정으로 고쳤습니다. ([환승인생](https://github.com/msjbkim03-svg/nextlife-backend#문제와-해결))
- **결제 금액 조작**: 서버가 금액을 다시 계산하고 PortOne의 실제 결제 금액과 같을 때만 예약을 저장했습니다. ([GOTT](https://github.com/msjbkim03-svg/GOTT#문제와-해결))

## 만든 기능

| 기능 | 구현한 내용 |
|---|---|
| **회원, 인증** | 구글 로그인, 이메일 인증번호, 5번 틀리면 reCAPTCHA, Access 30분과 Refresh 14일 토큰 |
| **실시간 채팅** | STOMP 메시지 전달, 구독 권한 검사, 정원 10명, 3초 도배 제한, 금칙어 |
| **인생 전시회** | 꽃을 남기면 WebSocket으로 바로 반영, 방명록, 카카오톡 공유, 하루 한 번만 세는 조회수 |
| **코스튬 상점** | 1인당 GDP에 맞춘 가격, 잔액 확인과 차감을 UPDATE 한 문장으로 처리 |
| **관리자** | 회원 관리, 채팅과 금칙어 관리 |
| **결제** (GOTT) | PortOne 결제 검증, 취소, 부분 환불, 쿠폰과 마일리지 적용 및 복구 |
| **여행 플래너** (GOTT) | 카카오 지도에 날짜별 장소와 경로 표시, 일정 저장 |

<details>
<summary><b>화면 보기</b></summary>
<br>
<table>
  <tr>
    <td width="50%" valign="top"><img src="images/gott.jpg" alt="GOTT 결제 화면"><br>GOTT 결제</td>
    <td width="50%" valign="top"><img src="images/login.png" alt="로그인 실패 뒤 로봇 확인이 나온 화면"><br>로그인</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="images/nextlife.jpg" alt="인생 전시회 목록 화면"><br>인생 전시회</td>
    <td width="50%" valign="top"><img src="images/chat.png" alt="마을에서 말풍선으로 대화하는 화면"><br>실시간 채팅</td>
  </tr>
</table>
</details>

## 기술

| 분야 | 기술 |
|---|---|
| **서버** | <img alt="Java" src="https://img.shields.io/badge/Java-1F4E8C?style=flat-square&logo=openjdk&logoColor=white"> <img alt="Spring Boot" src="https://img.shields.io/badge/Spring%20Boot-1F4E8C?style=flat-square&logo=springboot&logoColor=white"> <img alt="Spring MVC" src="https://img.shields.io/badge/Spring%20MVC-1F4E8C?style=flat-square&logo=spring&logoColor=white"> <img alt="MyBatis" src="https://img.shields.io/badge/MyBatis-1F4E8C?style=flat-square"> <img alt="WebSocket" src="https://img.shields.io/badge/WebSocket-1F4E8C?style=flat-square"> |
| **화면** | <img alt="React" src="https://img.shields.io/badge/React-1F4E8C?style=flat-square&logo=react&logoColor=white"> <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-1F4E8C?style=flat-square&logo=javascript&logoColor=white"> <img alt="HTML5" src="https://img.shields.io/badge/HTML5-1F4E8C?style=flat-square&logo=html5&logoColor=white"> <img alt="CSS" src="https://img.shields.io/badge/CSS-1F4E8C?style=flat-square"> |
| **데이터** | <img alt="Oracle" src="https://img.shields.io/badge/Oracle-1F4E8C?style=flat-square"> <img alt="Redis" src="https://img.shields.io/badge/Redis-1F4E8C?style=flat-square&logo=redis&logoColor=white"> |
| **테스트, 도구** | <img alt="JUnit" src="https://img.shields.io/badge/JUnit-1F4E8C?style=flat-square&logo=junit5&logoColor=white"> <img alt="Git" src="https://img.shields.io/badge/Git-1F4E8C?style=flat-square&logo=git&logoColor=white"> <img alt="GitHub" src="https://img.shields.io/badge/GitHub-1F4E8C?style=flat-square&logo=github&logoColor=white"> |

## 활동

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/activity-dark.svg">
  <img src="images/activity-light.svg" width="100%" alt="프로젝트 활동: 커밋 수, 병합된 PR, 커밋한 날, 사용 언어">
</picture>

<sub>팀 저장소에서 <code>재영</code>, <code>kms</code>로 표시된 커밋도 모두 제가 작성했습니다. 활동 그림은 이 커밋까지 합쳐 <a href="scripts/activity.py">스크립트</a>로 세고, 매주 자동으로 갱신합니다.</sub>

## 교육, 수상

- 한국정보교육원 자바 풀스택 과정 (2026.06 ~ 2026.12)
- '환승인생'으로 한국정보교육원 프로젝트 최우수상 (2026.12)
