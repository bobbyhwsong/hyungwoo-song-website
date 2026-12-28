// Studies shown on the research page. Add `media` to put a picture or a video on the left.
// image: { type: 'image', src: '/assets/research/x.jpg', alt: {...} }
// video: { type: 'video', src: '/assets/research/x.mp4', poster: '/assets/research/x.jpg', alt: {...} }
import type { Tag } from './tags';

type T = { en: string; ko: string };
export type Media = { type: 'image' | 'video'; src: string; poster?: string; alt: T; fit?: 'cover' | 'contain' };
export type Study = { id: string; line: Interest['id']; label: T; title: T; desc: T; venue: string; url?: string; media?: Media };

// The three fields in the owner's drawing (ResearchFigure.astro), in the order shown on the research page. `tag` links to the matching papers.
export type Interest = { id: 'decisions' | 'conversation' | 'accessibility'; tag: Tag; title: T; text: T };
export const interests: Interest[] = [
  {
    id: 'decisions', tag: 'decisions',
    title: { en: 'Decision support', ko: '의사결정 지원' },
    text: {
      en: 'I help people decide where to go, what to buy, and what to tell a doctor. People look at other people’s experiences before they decide, but it is hard to find someone like them. In my dissertation, AI shows people themselves doing it, and I test whether that helps them decide.',
      ko: '어디로 갈지, 무엇을 살지, 의사에게 무엇을 말할지 정하는 사람을 돕습니다. 사람들은 결정하기 전에 다른 사람의 경험을 참고하지만, 나와 닮은 사람은 찾기 어렵습니다. 박사논문에서는 AI로 ‘그 일을 하는 내 모습’을 만들어 보여 주고, 이것이 결정에 도움이 되는지 확인합니다.'
    }
  },
  {
    id: 'conversation', tag: 'conversation',
    title: { en: 'Conversational AI', ko: '대화형 AI' },
    text: {
      en: 'I build AI that talks with people as they shop, watch baseball, and learn history. How an AI talks, and whose role it takes, changes how people think and feel. In class, I look at how students still do the thinking themselves when AI gives them the answer right away.',
      ko: '쇼핑할 때, 야구를 볼 때, 역사를 배울 때 사람과 대화하는 AI를 만듭니다. AI가 누구의 역할을 맡아 어떻게 말하느냐에 따라 사람의 생각과 기분이 달라집니다. 수업에서는 AI가 답을 바로 주더라도 학생이 직접 생각하며 배우게 하는 방법을 찾습니다.'
    }
  },
  {
    id: 'accessibility', tag: 'accessibility',
    title: { en: 'Information access', ko: '정보 접근성' },
    text: {
      en: 'I help blind people, students with disabilities, and North Korean defectors get information. Blind readers get only the image description someone wrote, so I build tools for writing descriptions that fit the reader’s context and culture, and tools that support students with disabilities in the classroom.',
      ko: '시각장애인, 장애 학생, 북한이탈주민이 정보를 얻도록 돕습니다. 시각장애인 독자는 누군가 써 둔 설명으로만 이미지를 접합니다. 그래서 독자의 맥락과 문화에 맞는 설명을 쓰도록 돕는 도구와, 교실에서 장애 학생을 돕는 도구를 만듭니다.'
    }
  }
];

export const studies: Study[] = [
  {
    id: 'self-referential-review', line: 'decisions', venue: 'SIGIR ’24', url: 'https://doi.org/10.1145/3626772.3657969',
    label: { en: 'Read', ko: '읽기' },
    title: { en: 'Self-Referential Review', ko: 'Self-Referential Review' },
    desc: { en: 'Rewrites other people’s reviews so they are set in the reader’s own situation.', ko: '다른 사람의 리뷰를 읽는 사람 자신의 상황에 놓이도록 고쳐 씁니다.' },
    media: { type: 'image', src: '/assets/research/self-referential-review.jpg', fit: 'contain', alt: { en: 'Diagram: a domain and a review, combined with personal information by AI, become a self-referential review.', ko: '도메인과 리뷰에 개인 정보를 더해 AI가 자기 참조 리뷰를 만드는 과정을 그린 그림.' } }
  },
  {
    id: 'crepe', line: 'decisions', venue: 'SIGIR ’26', url: 'https://doi.org/10.1145/3805712.3809984',
    label: { en: 'Talk', ko: '대화하기' },
    title: { en: 'CRePe', ko: 'CRePe' },
    desc: { en: 'Lets the user talk with an AI shopping agent that mirrors them, and shows how that persona changes what the user thinks through.', ko: '사용자를 닮은 AI 쇼핑 에이전트와 대화하게 하고, 그 페르소나가 사용자가 따져 보는 것을 어떻게 바꾸는지 봅니다.' },
    media: { type: 'image', src: '/assets/research/crepe.jpg', fit: 'contain', alt: { en: 'Overview of the two studies: Study 1 compares product search with an AI shopping agent, Study 2 compares neutral, self-mirroring, and relational peer agents.', ko: '두 연구의 개요: 연구 1은 상품 검색과 AI 쇼핑 에이전트를 비교하고, 연구 2는 중립, 자기 거울, 관계적 동료 에이전트를 비교합니다.' } }
  },
  {
    id: 'medibridge', line: 'decisions', venue: 'CHI ’26', url: 'https://doi.org/10.1145/3772318.3790752',
    label: { en: 'Do', ko: '해 보기' },
    title: { en: 'MediBridge', ko: 'MediBridge' },
    desc: { en: 'Lets newcomers to a health system rehearse a doctor’s visit first, then gives what they practiced back to them as their own.', ko: '낯선 의료 체계에 온 사람이 진료를 미리 연습하게 하고, 연습한 내용을 정리해 그 사람에게 돌려줍니다.' },
    media: { type: 'image', src: '/assets/research/medibridge.jpg', fit: 'contain', alt: { en: 'MediBridge in three steps: a patient struggles to explain symptoms, practices with the MediBridge chat on a phone, then shows the doctor a Helper Note.', ko: 'MediBridge의 세 단계: 증상을 설명하지 못하는 환자, 휴대폰으로 MediBridge와 연습하는 모습, 의사에게 Helper Note를 보여 주는 모습.' } }
  },
  {
    id: 'emobridge', line: 'accessibility', venue: 'ASSETS ’24', url: 'https://doi.org/10.1145/3663548.3675629',
    label: { en: 'Classroom', ko: '교실' },
    title: { en: 'EmoBridge', ko: 'EmoBridge' },
    desc: { en: 'Connects students with disabilities and their peer note-takers through emoji and real-time sharing.', ko: '장애 학생과 필기 도우미가 이모지와 실시간 공유로 소통하게 합니다.' },
    media: { type: 'image', src: '/assets/research/emobridge.jpg', fit: 'contain', alt: { en: 'The EmoBridge note-taking interface with note-taking and chit-chat emoji panels beside a shared class note.', ko: '공유 수업 노트 옆에 필기 이모지와 대화 이모지 패널이 있는 EmoBridge 필기 화면.' } }
  },
  {
    id: 'altauthor', line: 'accessibility', venue: 'IUI ’25 Companion', url: 'https://doi.org/10.1145/3708557.3716366',
    label: { en: 'Context', ko: '맥락' },
    title: { en: 'AltAuthor', ko: 'AltAuthor' },
    desc: { en: 'Helps authors write alt text that fits where an image appears, using image classification and a multimodal model.', ko: '이미지 분류와 멀티모달 모델을 써서, 이미지가 쓰인 맥락에 맞는 대체 텍스트를 쓰도록 돕습니다.' },
    media: { type: 'image', src: '/assets/research/altauthor.jpg', fit: 'contain', alt: { en: 'The AltAuthor interface: a dashboard of page URLs, an editing panel with original, AI-generated, and customized alt text, and a live preview of the page.', ko: 'AltAuthor 화면: 페이지 URL 대시보드, 원래·AI 생성·수정 대체 텍스트를 고치는 편집 영역, 페이지 미리보기.' } }
  },
  {
    id: 'altcat', line: 'accessibility', venue: 'ASSETS ’25 Demo', url: 'https://doi.org/10.1145/3663547.3759732',
    label: { en: 'Culture', ko: '문화' },
    title: { en: 'AltCAT', ko: 'AltCAT' },
    desc: { en: 'Generates alt text and translates it with the reader’s culture in mind.', ko: '대체 텍스트를 만들고, 독자의 문화에 맞게 번역합니다.' },
    media: { type: 'video', src: '/assets/research/altcat-demo.mp4', poster: '/assets/research/altcat-demo-poster.jpg', alt: { en: 'AltCAT demo: generating alt text for a website and translating it into Spanish, shown at double speed.', ko: 'AltCAT 시연: 웹사이트의 대체 텍스트를 만들고 스페인어로 번역하는 모습(2배속).' } }
  },
  {
    id: 'alt-text-criteria', line: 'accessibility', venue: 'ASSETS ’26', url: 'https://doi.org/10.1145/3797867.3828985',
    label: { en: 'Criteria', ko: '기준' },
    title: { en: 'Alt text criteria for shopping', ko: '쇼핑 대체 텍스트 기준' },
    desc: { en: 'Turns blind and low-vision shoppers’ feedback into criteria for judging AI-generated alt text in e-commerce.', ko: '시각장애인과 저시력 쇼핑객의 피드백으로 AI가 만든 상품 이미지 대체 텍스트를 판단할 기준을 만듭니다.' },
    media: { type: 'image', src: '/assets/research/alt-text-criteria.jpg', fit: 'contain', alt: { en: 'Research process: Study 1 with 15 blind and low-vision participants found three needs, a four-stage workflow turned them into domain-specific criteria, and Study 2 with 11 participants tested them.', ko: '연구 과정: 시각장애·저시력 참여자 15명의 연구 1에서 세 가지 요구를 찾고, 4단계 과정으로 분야별 기준을 만든 뒤, 11명의 연구 2에서 검증했습니다.' } }
  },
  {
    id: 'bleacherbot', line: 'conversation', venue: 'CHI ’25', url: 'https://doi.org/10.1145/3706598.3714178',
    label: { en: 'Watching sports', ko: '경기 관람' },
    title: { en: 'BleacherBot', ko: 'BleacherBot' },
    desc: { en: 'An AI agent that watches sports games with you, built around the feeling of cheering together.', ko: '스포츠 경기를 함께 보는 AI 에이전트입니다. 같이 응원하는 느낌을 중심에 두고 만들었습니다.' },
    media: { type: 'image', src: '/assets/research/bleacherbot.jpg', fit: 'contain', alt: { en: 'Cartoon of a robot and a baseball fan watching a game on TV and cheering a home run together.', ko: '로봇과 야구팬이 TV로 경기를 보다가 홈런에 함께 환호하는 만화.' } }
  },
  {
    id: 'debsim', line: 'conversation', venue: 'ITS 2026', url: 'https://doi.org/10.1007/978-3-032-31660-8_1',
    label: { en: 'Debate', ko: '토론' },
    title: { en: 'DEBSIM', ko: 'DEBSIM' },
    desc: { en: 'An LLM debate tutor with deliberate hard steps, so students use what they learn in new situations.', ko: 'LLM 토론 튜터에 일부러 어려운 단계를 넣어, 배운 것을 다른 상황에서도 쓰게 했습니다.' },
    media: { type: 'image', src: '/assets/research/debsim.jpg', fit: 'contain', alt: { en: 'A student overwhelmed by sources without DEBSIM; with DEBSIM, the student forms an argument, adds evidence and simulates counterarguments, then debates in person.', ko: 'DEBSIM 없이 자료에 파묻힌 학생, DEBSIM으로 주장을 세우고 근거를 보강하고 반론을 연습하는 학생, 실제 토론에 나선 학생을 그린 그림.' } }
  },
  {
    id: 'historiacraft', line: 'conversation', venue: 'AIED 2026', url: 'https://doi.org/10.1007/978-3-032-29760-0_48',
    label: { en: 'History class', ko: '역사 수업' },
    title: { en: 'HistoriaCraft', ko: 'HistoriaCraft' },
    desc: { en: 'We looked at how teachers run history lessons where students talk with AI characters and create their own.', ko: '학생이 AI 역사 인물과 대화하고 직접 인물을 만드는 수업을 교사가 어떻게 이끄는지 살폈습니다.' },
    media: { type: 'image', src: '/assets/research/historiacraft.jpg', fit: 'contain', alt: { en: 'HistoriaCraft screens: in exploration mode a user chats with historical characters, in creation mode they make characters and quests.', ko: 'HistoriaCraft 화면: 탐색 모드에서는 역사 인물과 대화하고, 창작 모드에서는 인물과 퀘스트를 만듭니다.' } }
  },
  {
    id: 'cinema-multiverse', line: 'conversation', venue: 'CHI ’25', url: 'https://doi.org/10.1145/3706598.3713641',
    label: { en: 'Talking about film', ko: '영화 이야기' },
    title: { en: 'Cinema Multiverse Lounge', ko: 'Cinema Multiverse Lounge' },
    desc: { en: 'Talking about a film with several AI agents widens how people read it.', ko: '여러 AI 에이전트와 영화 이야기를 나누면 해석의 폭이 넓어집니다.' },
    media: { type: 'image', src: '/assets/research/cinema-multiverse.jpg', fit: 'contain', alt: { en: 'Cartoon of a person at a round table with AI agents playing a director, an actor, a character and audience members.', ko: '감독, 배우, 등장인물, 관객 역할을 맡은 AI 에이전트들과 둥근 탁자에 앉은 사람을 그린 만화.' } }
  },
  {
    id: 'pragmatic-markers', line: 'conversation', venue: 'CHI EA ’25', url: 'https://doi.org/10.1145/3706599.3719797',
    label: { en: 'Voice', ko: '음성' },
    title: { en: '“I feel you, but...”', ko: '“I feel you, but...”' },
    desc: { en: 'We tested how far a voice agent goes with fillers like “oh, I see” before it sounds unnatural.', ko: '음성 에이전트가 “아, 그렇군요” 같은 말을 붙일 때 어디까지 자연스럽게 들리는지 실험했습니다.' },
    media: { type: 'image', src: '/assets/research/pragmatic-markers.jpg', fit: 'contain', alt: { en: 'A participant talking to a voice agent on a laptop, sample replies that begin with “Ah” and “Well”, and a diagram of the system.', ko: '노트북의 음성 에이전트와 대화하는 참가자, “Ah”와 “Well”로 시작하는 응답 예시, 시스템 구조도.' } }
  }
];
