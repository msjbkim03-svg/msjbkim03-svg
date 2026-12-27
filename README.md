<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/banner-dark.svg">
  <img src="images/banner-light.svg" width="100%" alt="김민승, 풀스택 개발자">
</picture>

Java·Spring 서버부터 React 화면까지 직접 만드는 신입 풀스택 개발자입니다.
배너의 캐릭터가 입은 옷과 탈것은 제가 '환승인생' 코스튬 상점에 넣으려고 디자인한 것입니다.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/activity-dark.svg">
  <img src="images/activity-light.svg" width="100%" alt="프로젝트 활동: 커밋 수, 병합된 PR, 커밋한 날, 사용 언어">
</picture>

## 프로젝트

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://www.nextlife.now"><img src="images/nextlife.jpg" alt="환승인생 인생 전시회 화면"></a>
      <h3>환승인생</h3>
      <p>국가 통계로 한 사람의 일생을 살아 보는 웹 게임</p>
      <ul>
        <li>3명 팀에서 요구사항 43개 중 21개 담당</li>
        <li>회원·인증, 실시간 채팅, 인생 전시회, 코스튬 상점</li>
        <li>프로젝트 막바지부터 혼자 로그인 토큰과 채팅을 Redis 기반으로 개선</li>
      </ul>
      <p><a href="https://www.nextlife.now">서비스</a> / <a href="https://github.com/msjbkim03-svg/lifeproject-backend">팀 프로젝트</a> / <a href="https://github.com/msjbkim03-svg/lifeproject-backend-v3">개인 고도화 v3</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/msjbkim03-svg/GOTT"><img src="images/gott.jpg" alt="GOTT 결제 화면"></a>
      <h3>GOTT</h3>
      <p>국내 여행지 탐색부터 숙소 예약, 일정 공유까지 하는 웹사이트</p>
      <ul>
        <li>4명 팀에서 결제, 여행 플래너, 마이페이지 담당</li>
        <li>PortOne 결제 검증, 취소, 부분 환불</li>
        <li>쿠폰·마일리지, 카카오 지도 일정</li>
      </ul>
      <p><a href="https://github.com/msjbkim03-svg/GOTT">저장소</a></p>
    </td>
  </tr>
</table>

## 이런 문제를 풀었습니다

- **결제 금액 조작**: 서버가 금액을 다시 계산하고 PortOne의 실제 결제 금액과 같을 때만 예약을 저장했습니다. ([GOTT](https://github.com/msjbkim03-svg/GOTT#문제와-해결))
- **훔친 토큰 재사용**: Refresh 토큰을 한 번 쓰면 교체하고, 이미 쓴 토큰이 다시 오면 그 회원의 토큰을 모두 지웁니다. ([v3](https://github.com/msjbkim03-svg/lifeproject-backend-v3#문제와-해결))
- **서버를 늘리면 갈라지는 채팅**: 접속자 명단을 Redis로 옮기고, 서버 두 대 상황을 테스트로 확인했습니다. ([v3](https://github.com/msjbkim03-svg/lifeproject-backend-v3#채팅-구조))
- **모두 같게 찍히는 IP**: nginx 뒤에서 어긋나던 로그인 실패 제한을 프록시 헤더 설정으로 고쳤습니다. ([환승인생](https://github.com/msjbkim03-svg/lifeproject-backend#문제와-해결))

## 기술

| 분야 | 기술 |
|---|---|
| **서버** | <img alt="Java" src="https://img.shields.io/badge/Java-B07219?style=flat-square&logo=openjdk&logoColor=white"> <img alt="Spring Boot" src="https://img.shields.io/badge/Spring%20Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white"> <img alt="Spring MVC" src="https://img.shields.io/badge/Spring%20MVC-6DB33F?style=flat-square&logo=spring&logoColor=white"> <img alt="MyBatis" src="https://img.shields.io/badge/MyBatis-B32629?style=flat-square"> <img alt="WebSocket" src="https://img.shields.io/badge/WebSocket-3B4A5E?style=flat-square"> |
| **화면** | <img alt="React" src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB"> <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black"> <img alt="HTML5" src="https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white"> <img alt="CSS" src="https://img.shields.io/badge/CSS-1572B6?style=flat-square"> |
| **데이터** | <img alt="Oracle" src="https://img.shields.io/badge/Oracle-C74634?style=flat-square"> <img alt="Redis" src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white"> |
| **테스트 · 도구** | <img alt="JUnit 5" src="https://img.shields.io/badge/JUnit%205-25A162?style=flat-square&logo=junit5&logoColor=white"> <img alt="Git" src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white"> <img alt="GitHub" src="https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white"> |

## 교육 · 수상

- 한국정보교육원 자바 풀스택 과정 (2026.06 ~ 2026.12)
- '환승인생'으로 한국정보교육원 프로젝트 최우수상 (2026.12)

<sub>팀 저장소에서 <code>재영</code>, <code>kms</code>로 표시된 커밋도 모두 제가 작성했습니다. 활동 그림은 이 커밋까지 합쳐 <a href="scripts/activity.py">스크립트</a>로 세고, 매주 자동으로 갱신합니다.</sub>
