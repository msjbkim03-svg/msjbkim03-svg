<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/banner-dark.svg">
  <img src="images/banner-light.svg" width="100%" alt="김민승, 풀스택 개발자">
</picture>

**포트폴리오 사이트: [kimminseung03.github.io](https://kimminseung03.github.io)**

Java·Spring 서버부터 React 화면까지 직접 만드는 신입 풀스택 개발자입니다.
배너의 캐릭터가 입은 옷과 탈것은 제가 '환승인생' 코스튬 상점에 넣으려고 디자인한 것입니다.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/activity-dark.svg">
  <img src="images/activity-light.svg" width="100%" alt="프로젝트 활동: 커밋 수, 병합된 PR, 커밋한 날, 사용 언어">
</picture>

## 환승인생에서 만든 기능

국가 통계로 한 사람의 일생을 살아 보는 웹 게임입니다. 3명 팀에서 요구사항 43개 중 21개를 맡아 그 기능의 서버와 화면을 함께 만들었고, 한국정보교육원 프로젝트 최우수상을 받았습니다.

| 순서 | 단계 | 내용 | 저장소 |
|---|---|---|---|
| 1 | **2차 프로젝트** | 3명이 만든 환승인생 첫 버전 | [서버](https://github.com/msjbkim03-svg/lifeproject-backend) / [화면](https://github.com/msjbkim03-svg/lifeproject-frontend) |
| 2 | **고도화** | 로그인 토큰과 채팅을 혼자 Redis 기반으로 다시 설계 | [서버](https://github.com/msjbkim03-svg/lifeproject-backend-v3) / [화면](https://github.com/msjbkim03-svg/lifeproject-frontend-v3) |
| 3 | **상용화 버전** | 지금 [nextlife.now](https://www.nextlife.now)에서 쓰는 코드 | [서버](https://github.com/msjbkim03-svg/nextlife-backend) / [화면](https://github.com/msjbkim03-svg/nextlife-frontend) |

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="images/nextlife.jpg" alt="인생 전시회 목록 화면">
      <h3>인생 전시회</h3>
      <ul>
        <li>끝난 인생을 회고전으로 여는 목록과 전시실</li>
        <li>꽃을 남기면 WebSocket으로 다른 관람객 화면에도 바로 반영</li>
        <li>방명록, 카카오톡 공유, 하루 한 번만 세는 조회수</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <img src="images/chat.png" alt="마을에서 말풍선으로 대화하는 화면">
      <h3>실시간 마을 채팅</h3>
      <ul>
        <li>STOMP로 캐릭터 이동과 말풍선을 실시간 전달</li>
        <li>그 나라에 사는 사람만 듣도록 구독 권한 검사</li>
        <li>장소별 대화 정원 10명, 3초 도배 제한, 금칙어</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="images/costume.png" alt="코스튬 상점 화면">
      <h3>코스튬 상점</h3>
      <ul>
        <li>상품 그림 35종 중 28종을 직접 디자인</li>
        <li>사는 나라의 1인당 GDP에 맞춘 가격, 탈것 나이 제한</li>
        <li>잔액 확인과 차감을 UPDATE 한 문장으로 처리</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <img src="images/login.png" alt="로그인 실패 뒤 로봇 확인이 나온 화면">
      <h3>회원 · 인증</h3>
      <ul>
        <li>가입, 로그인, 아이디·비밀번호 찾기, 마이페이지</li>
        <li>구글 로그인, 이메일 인증번호, 5번 틀리면 reCAPTCHA</li>
        <li>Access 30분 + Refresh 14일 토큰을 Redis로 관리</li>
      </ul>
    </td>
  </tr>
</table>

관리자용 회원 관리와 채팅·금칙어 관리, 퀘스트 선택 화면도 만들었습니다.

## 1차 프로젝트 GOTT에서 만든 기능

국내 여행지 탐색부터 숙소 예약, 일정 공유까지 하는 웹사이트입니다. 4명 팀에서 결제, 여행 플래너, 마이페이지를 맡았습니다. [저장소](https://github.com/msjbkim03-svg/GOTT)

<table>
  <tr>
    <td width="50%" valign="top"><img src="images/gott.jpg" alt="GOTT 결제 화면"></td>
    <td width="50%" valign="top">
      <ul>
        <li><b>결제</b>: PortOne 결제 검증, 취소, 부분 환불</li>
        <li><b>혜택</b>: 쿠폰과 마일리지 적용, 취소하면 복구</li>
        <li><b>여행 플래너</b>: 카카오 지도에 날짜별 장소와 경로 표시, AJAX 저장</li>
        <li><b>마이페이지</b>: 예약 내역, 쿠폰함, 마일리지, 리뷰, 찜</li>
      </ul>
    </td>
  </tr>
</table>

## 이런 문제를 풀었습니다

- **훔친 토큰 재사용**: Refresh 토큰을 한 번 쓰면 교체하고, 이미 쓴 토큰이 뒤늦게 다시 오면 훔친 것으로 보고 그 회원의 토큰을 모두 지웁니다. ([v3](https://github.com/msjbkim03-svg/lifeproject-backend-v3#문제와-해결))
- **서버를 늘리면 갈라지는 채팅**: 접속자 명단을 Redis로 옮기고, 서버 두 대 상황을 테스트로 확인했습니다. ([v3](https://github.com/msjbkim03-svg/lifeproject-backend-v3#채팅-구조))
- **모두 같게 찍히는 IP**: nginx 뒤에서 어긋나던 로그인 실패 제한을 프록시 헤더 설정으로 고쳤습니다. ([환승인생](https://github.com/msjbkim03-svg/nextlife-backend#문제와-해결))
- **결제 금액 조작**: 서버가 금액을 다시 계산하고 PortOne의 실제 결제 금액과 같을 때만 예약을 저장했습니다. ([GOTT](https://github.com/msjbkim03-svg/GOTT#문제와-해결))

## 기술

| 분야 | 기술 |
|---|---|
| **서버** | <img alt="Java" src="https://img.shields.io/badge/Java-B07219?style=flat-square&logo=openjdk&logoColor=white"> <img alt="Spring Boot" src="https://img.shields.io/badge/Spring%20Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white"> <img alt="Spring MVC" src="https://img.shields.io/badge/Spring%20MVC-6DB33F?style=flat-square&logo=spring&logoColor=white"> <img alt="MyBatis" src="https://img.shields.io/badge/MyBatis-B32629?style=flat-square"> <img alt="WebSocket" src="https://img.shields.io/badge/WebSocket-3B4A5E?style=flat-square"> |
| **화면** | <img alt="React" src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB"> <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black"> <img alt="HTML5" src="https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white"> <img alt="CSS" src="https://img.shields.io/badge/CSS-1572B6?style=flat-square"> |
| **데이터** | <img alt="Oracle" src="https://img.shields.io/badge/Oracle-C74634?style=flat-square"> <img alt="Redis" src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white"> |
| **테스트 · 도구** | <img alt="JUnit" src="https://img.shields.io/badge/JUnit-25A162?style=flat-square&logo=junit5&logoColor=white"> <img alt="Git" src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white"> <img alt="GitHub" src="https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white"> |

## 교육 · 수상

- 한국정보교육원 자바 풀스택 과정 (2026.06 ~ 2026.12)
- '환승인생'으로 한국정보교육원 프로젝트 최우수상 (2026.12)

<sub>팀 저장소에서 <code>재영</code>, <code>kms</code>로 표시된 커밋도 모두 제가 작성했습니다. 활동 그림은 이 커밋까지 합쳐 <a href="scripts/activity.py">스크립트</a>로 세고, 매주 자동으로 갱신합니다.</sub>
