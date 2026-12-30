<img src="images/hero.svg" width="100%" alt="김민승, 풀스택 개발자. 화면부터 서버까지 직접 만듭니다">

<p align="center">
  <a href="https://kimminseung03.github.io"><img alt="포트폴리오 kimminseung03.github.io" src="https://img.shields.io/badge/포트폴리오-kimminseung03.github.io-1F4E8C?style=for-the-badge&labelColor=12294D"></a>
  <a href="https://www.nextlife.now"><img alt="배포 주소 www.nextlife.now" src="https://img.shields.io/badge/배포%20주소-www.nextlife.now-6D3FB0?style=for-the-badge&labelColor=43267A"></a>
</p>

로그인, 실시간 채팅, 결제 기능을 화면부터 서버까지 만들었습니다. 팀으로 만든 환승인생은 각자 고도화한 내용을 합쳐 배포했고, 지금은 상용화를 준비하고 있습니다. 금액과 권한은 서버에서 다시 확인하고, 만든 뒤에도 문제를 찾아 고칩니다.

## 프로젝트

<p align="center">
  <a href="https://github.com/msjbkim03-svg/lifeproject-backend"><picture><source media="(prefers-color-scheme: dark)" srcset="images/card-life-dark.svg"><img src="images/card-life-light.svg" width="49%" alt="환승인생. 2차 프로젝트, 최우수상. 요구사항 43개 중 21개 담당"></picture></a>
  <a href="https://github.com/msjbkim03-svg/lifeproject-backend-v3"><picture><source media="(prefers-color-scheme: dark)" srcset="images/card-v3-dark.svg"><img src="images/card-v3-light.svg" width="49%" alt="환승인생 v3. 고도화, 혼자 진행. 로그인 토큰 유효 시간 3시간에서 30분으로"></picture></a>
  <a href="https://github.com/msjbkim03-svg/nextlife-backend"><picture><source media="(prefers-color-scheme: dark)" srcset="images/card-live-dark.svg"><img src="images/card-live-light.svg" width="49%" alt="www.nextlife.now. 배포 완료, 상용화 준비 중. JUnit 테스트 47개"></picture></a>
  <a href="https://github.com/msjbkim03-svg/GOTT"><picture><source media="(prefers-color-scheme: dark)" srcset="images/card-gott-dark.svg"><img src="images/card-gott-light.svg" width="49%" alt="GOTT. 1차 프로젝트. 결제, 여행 플래너, 마이페이지 담당"></picture></a>
</p>

카드를 누르면 서버 코드로 갑니다. 화면 코드: [환승인생](https://github.com/msjbkim03-svg/lifeproject-frontend), [환승인생 v3](https://github.com/msjbkim03-svg/lifeproject-frontend-v3), [상용화 준비 버전](https://github.com/msjbkim03-svg/nextlife-frontend)

## 해결한 문제

- **훔친 토큰 재사용**: Refresh 토큰을 한 번 쓰면 교체하고, 이미 쓴 토큰이 뒤늦게 다시 오면 훔친 것으로 보고 그 회원의 토큰을 모두 지웁니다. ([v3](https://github.com/msjbkim03-svg/lifeproject-backend-v3#문제와-해결))
- **서버를 늘리면 갈라지는 채팅**: 접속자 명단을 Redis로 옮기고, 서버 두 대 상황을 테스트로 확인했습니다. ([v3](https://github.com/msjbkim03-svg/lifeproject-backend-v3#채팅-구조))
- **모두 같게 찍히는 IP**: nginx 뒤에서 어긋나던 로그인 실패 제한을 프록시 헤더 설정으로 고쳤습니다. ([환승인생](https://github.com/msjbkim03-svg/lifeproject-backend#문제와-해결))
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

<picture><source media="(prefers-color-scheme: dark)" srcset="images/tech-dark.svg"><img src="images/tech-light.svg" width="100%" alt="서버: Java, Spring Boot, Spring MVC, MyBatis, WebSocket. 화면: React, JavaScript, Vite, HTML5, CSS. 데이터와 배포: Oracle, Redis, nginx, GCP, Firebase. 테스트와 도구: JUnit, Git, GitHub"></picture>

## 활동

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/commits-dark.svg">
  <img src="images/commits-light.svg" width="100%" alt="프로젝트 활동: 커밋 수, 병합된 PR, 커밋한 날, 사용 언어">
</picture>

<sub>팀 저장소에서 <code>재영</code>, <code>kms</code>로 표시된 커밋도 모두 제가 작성했습니다. 활동 그림은 이 커밋까지 합쳐 <a href="scripts/activity.py">스크립트</a>로 세고, 매주 자동으로 갱신합니다.</sub>

## 교육, 수상

- 한국정보교육원 자바 풀스택 과정 (2026.06 ~ 2026.12)
- '환승인생'으로 한국정보교육원 프로젝트 최우수상 (2026.12)
