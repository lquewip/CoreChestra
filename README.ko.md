# Agent Orchestration for Codex

**Codex가 작업을 나눌 시점과 검토 깊이를 정하고, 다음 세션이 이어서 일할 수 있도록 기록을 남기는 스킬입니다.**

[English](README.md) · [빠른 시작](#빠른-시작) · [검증 단계](skills/agent-orchestration/references/verification.md) · [인수인계 양식](skills/agent-orchestration/assets/HANDOFF.template.md)

**v0.1.0**  ·  미리보기  ·  Markdown 기반  ·  별도 실행 환경 불필요

작은 수정 하나로 시작한 릴리스 검토가 여러 기능이 얽힌 작업으로 커질 수 있습니다. 이 스킬은 각자 확인할 수 있는 부분을 나누고, 변경 사항이 서로 미치는 영향은 총괄이 확인하도록 안내합니다. 디버깅이 길어지면 주요 결정과 다음 작업을 기록합니다.

## 빠른 시작

1. [`agent-orchestration` 폴더](skills/agent-orchestration) 전체를 프로젝트의 `.agents/skills/` 아래에 복사합니다. 설치 후 `.agents/skills/agent-orchestration/SKILL.md`가 있어야 합니다.
2. Codex에서 프로젝트를 엽니다. 스킬이 보이지 않으면 Codex를 다시 시작합니다. 다른 설치 위치는 [공식 스킬 안내](https://learn.chatgpt.com/docs/build-skills)를 참고하세요.
3. 변경 사항이 있는 프로젝트에서 다음과 같이 요청합니다.

```text
$agent-orchestration으로 현재 변경 사항을 릴리스 전에 검토해 줘.
파일은 수정하지 말고 변경 사항끼리 영향을 주는 부분을 중점적으로 봐 줘.
```

## 작업에 따라 어떻게 달라지나요?

| 상황 | 스킬이 권장하는 방식 |
| --- | --- |
| 간단한 수정 | 한 명이 직접 처리하고 바뀐 동작을 확인합니다. |
| 여러 기능이 함께 변경됨 | 독립적인 검토를 나누고 총괄이 기능 간 영향을 확인합니다. |
| 두 작업자가 같은 파일을 수정해야 함 | 수정 담당자를 한 명으로 정하거나 작업 공간을 분리합니다. |
| 조사가 다음 세션까지 이어질 가능성이 있음 | 결정 사항, 실패한 접근법, 다음 확인 항목을 비공개로 기록합니다. |

**작업 속도와 검증 강도는 따로 정합니다.** 급할 때는 검증 기준을 유지하면서 독립적인 검토를 병렬로 진행할 수 있습니다. Max 추론은 사용자의 명시적인 요청이나 승인이 있어야 합니다.

## 스킬 구성

[핵심 지침](skills/agent-orchestration/SKILL.md) · [작업 위임](skills/agent-orchestration/references/delegation.md) · [검증](skills/agent-orchestration/references/verification.md) · [작업 인수인계](skills/agent-orchestration/references/continuity.md)

작업에 필요한 세부 지침만 선택적으로 읽습니다. 사용 가능한 모델, 에이전트 수, 세션 관리 기능은 실행 환경에 따라 달라집니다. 스킬 자체가 사용량을 강제로 제한하거나 권한을 부여하지 않으며, 모든 작업의 복구를 보장하지는 않습니다.

## 인수인계 기록 보호

저장소에는 빈 양식만 포함합니다. 작성한 기록은 버전 관리 대상에서 제외하고, 대화 원문이나 개인 설정, 인증 정보, 원본 로그를 공유 자료에 넣지 마세요. 이 저장소는 기본적으로 새 파일을 무시하므로 배포 파일을 추가할 때는 허용 목록과 커밋할 변경 사항을 함께 확인하세요.

## 다음 단계

작업 중단 후 복구, 검수 의견 충돌, 여러 작업을 동시에 인수인계하는 사례를 추가할 예정입니다.
