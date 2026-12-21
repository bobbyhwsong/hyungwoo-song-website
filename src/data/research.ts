// Studies shown on the research page. Add `media` to put a picture or a video on the left.
// image: { type: 'image', src: '/assets/research/x.jpg', alt: {...} }
// video: { type: 'video', src: '/assets/research/x.mp4', poster: '/assets/research/x.jpg', alt: {...} }
type T = { en: string; ko: string };
export type Media = { type: 'image' | 'video'; src: string; poster?: string; alt: T; fit?: 'cover' | 'contain' };
export type Study = { id: string; line: 'decisions' | 'accessibility'; label: T; title: T; desc: T; venue: string; url?: string; media?: Media };

export const studies: Study[] = [
  {
    id: 'self-referential-review', line: 'decisions', venue: 'SIGIR ’24', url: 'https://doi.org/10.1145/3626772.3657969',
    label: { en: 'Read', ko: '읽기' },
    title: { en: 'Self-Referential Review', ko: 'Self-Referential Review' },
    desc: { en: 'Rewrites other people’s reviews so they are set in the reader’s own situation.', ko: '다른 사람의 리뷰를 읽는 사람 자신의 상황에 놓이도록 고쳐 씁니다.' }
  },
  {
    id: 'crepe', line: 'decisions', venue: 'SIGIR ’26', url: 'https://doi.org/10.1145/3805712.3809984',
    label: { en: 'Talk', ko: '대화하기' },
    title: { en: 'CRePe', ko: 'CRePe' },
    desc: { en: 'Lets the user talk with an AI shopping agent that mirrors them, and shows how that persona changes what the user thinks through.', ko: '사용자를 닮은 AI 쇼핑 에이전트와 대화하게 하고, 그 페르소나가 사용자가 따져 보는 것을 어떻게 바꾸는지 봅니다.' }
  },
  {
    id: 'medibridge', line: 'decisions', venue: 'CHI ’26', url: 'https://doi.org/10.1145/3772318.3790752',
    label: { en: 'Do', ko: '해 보기' },
    title: { en: 'MediBridge', ko: 'MediBridge' },
    desc: { en: 'Lets newcomers to a health system rehearse a doctor’s visit first, then gives what they practiced back to them as their own.', ko: '낯선 의료 체계에 온 사람이 진료를 미리 연습하게 하고, 연습한 내용을 그 사람의 것으로 돌려줍니다.' },
    media: { type: 'image', src: '/assets/research/medibridge.jpg', fit: 'contain', alt: { en: 'MediBridge in three steps: a patient struggles to explain symptoms, practices with the MediBridge chat on a phone, then shows the doctor a Helper Note.', ko: 'MediBridge의 세 단계: 증상을 설명하지 못하는 환자, 휴대폰으로 MediBridge와 연습하는 모습, 의사에게 Helper Note를 보여 주는 모습.' } }
  },
  {
    id: 'emobridge', line: 'accessibility', venue: 'ASSETS ’24', url: 'https://doi.org/10.1145/3663548.3675629',
    label: { en: 'Classroom', ko: '교실' },
    title: { en: 'EmoBridge', ko: 'EmoBridge' },
    desc: { en: 'Connects students with disabilities and their peer note-takers through emoji and real-time sharing.', ko: '이모지와 실시간 공유로 장애 학생과 필기 도우미를 잇습니다.' }
  },
  {
    id: 'altauthor', line: 'accessibility', venue: 'IUI ’25 Companion', url: 'https://doi.org/10.1145/3708557.3716366',
    label: { en: 'Context', ko: '맥락' },
    title: { en: 'AltAuthor', ko: 'AltAuthor' },
    desc: { en: 'Helps authors write alt text that fits where an image appears, using image classification and a multimodal model.', ko: '이미지 분류와 멀티모달 모델을 써서, 이미지가 놓인 자리에 맞는 대체 텍스트를 쓰도록 돕습니다.' }
  },
  {
    id: 'altcat', line: 'accessibility', venue: 'ASSETS ’25 Demo', url: 'https://doi.org/10.1145/3663547.3759732',
    label: { en: 'Culture', ko: '문화' },
    title: { en: 'AltCAT', ko: 'AltCAT' },
    desc: { en: 'Generates alt text and translates it with the reader’s culture in mind.', ko: '대체 텍스트를 만들고, 독자의 문화에 맞게 번역합니다.' }
  },
  {
    id: 'alt-text-criteria', line: 'accessibility', venue: 'ASSETS ’26', url: 'https://doi.org/10.1145/3797867.3828985',
    label: { en: 'Criteria', ko: '기준' },
    title: { en: 'Alt text criteria for shopping', ko: '쇼핑 대체 텍스트 기준' },
    desc: { en: 'Turns blind and low-vision shoppers’ feedback into criteria for judging AI-generated alt text in e-commerce.', ko: '시각장애인과 저시력 쇼핑객의 피드백을 AI가 만든 상품 이미지 대체 텍스트를 판단하는 기준으로 옮깁니다.' }
  }
];
