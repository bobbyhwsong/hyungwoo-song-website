import type { Lang } from './profile';

// 메일이나 카톡으로 링크를 보낼 때 뜨는 제목과 설명. 여기 없는 페이지는 그 페이지의 title과 description을 쓴다.
export const site = 'https://www.hyungwoosong.com';

// /assets is cached for a year: use a new file name whenever a picture changes
export const card: Record<Lang, { src: string; alt: string }> = {
  en: {
    src: '/assets/card/hyungwoo-song-en-20261228.jpg',
    alt: 'A clay figure of Hyungwoo Song waves under a big tree, together with a wheelchair user, a signer, a blind person with a guide dog, a child with a running blade, an older person and animals.'
  },
  ko: {
    src: '/assets/card/hyungwoo-song-ko-20261228.jpg',
    alt: '큰 나무 아래에서 송형우를 닮은 점토 인형이 손을 흔들고, 휠체어를 탄 사람, 수어를 하는 사람, 안내견과 함께 있는 시각장애인, 의족을 한 아이, 노인, 동물들이 함께 있습니다.'
  }
};

export const previews: Record<string, { title: string; description: string }> = {
  '/': { title: 'Hyungwoo Song', description: 'I want a world where we all live together. I study how AI helps with what people actually need, at Seoul National University.' },
  '/research/': { title: 'Research by Hyungwoo Song', description: 'How AI helps people decide, learn, talk with each other, and get information that fits them.' },
  '/publications/': { title: 'Papers by Hyungwoo Song', description: 'Papers on AI in healthcare, shopping, education and accessibility. Some have a page where you try the idea yourself.' },
  '/about/': { title: 'About Hyungwoo Song', description: 'I want a world where we all live together. Three questions I keep asking about it.' },
  '/cv/': { title: 'CV of Hyungwoo Song', description: 'Ph.D. student in Intelligence and Information at Seoul National University. Education, teaching and awards, with a PDF.' },
  '/ko/': { title: '송형우', description: '다 같이 사는 세상을 만들고 싶습니다. 서울대학교에서 사람에게 정말 필요한 일을 AI로 돕는 방법을 연구합니다.' },
  '/ko/research/': { title: '송형우의 연구', description: '사람이 결정하고, 배우고, 대화하고, 자기에게 맞는 정보를 얻는 일을 AI가 어떻게 도울지 연구합니다.' },
  '/ko/publications/': { title: '송형우의 논문', description: '의료, 쇼핑, 교육, 접근성에서 AI를 다룬 논문입니다. 몇 편은 직접 해 볼 수 있는 페이지가 있습니다.' },
  '/ko/about/': { title: '송형우를 소개합니다', description: '다 같이 사는 세상을 만들고 싶습니다. 그 세상에 대해 자주 생각하는 질문 세 가지를 적었습니다.' },
  '/ko/cv/': { title: '송형우 CV', description: '서울대학교 지능정보융합학과 박사과정. 학력, 강의, 수상 내역과 PDF가 있습니다.' }
};
