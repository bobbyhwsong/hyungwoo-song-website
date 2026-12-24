// Tags shown on papers and used as filters on the publications page.
// 'field' = where the work happens, 'topic' = what it is about. Give each paper about three.
export const tags = {
  accessibility: { group: 'field', en: 'Accessibility', ko: '접근성' },
  education: { group: 'field', en: 'Education', ko: '교육' },
  healthcare: { group: 'field', en: 'Healthcare', ko: '의료' },
  shopping: { group: 'field', en: 'Shopping', ko: '쇼핑' },
  work: { group: 'field', en: 'Work', ko: '일' },
  leisure: { group: 'field', en: 'Sports & film', ko: '스포츠·영화' },
  decisions: { group: 'topic', en: 'Decision-making', ko: '의사결정' },
  thinking: { group: 'topic', en: 'Thinking & understanding', ko: '생각과 이해' },
  information: { group: 'topic', en: 'Information access', ko: '정보 접근' },
  conversation: { group: 'topic', en: 'Conversational AI', ko: '대화형 AI' },
  personalization: { group: 'topic', en: 'Personalization', ko: '개인화' },
  social: { group: 'topic', en: 'Emotion & relationships', ko: '감정과 관계' },
  control: { group: 'topic', en: 'User control', ko: '사용자 통제권' },
  society: { group: 'topic', en: 'AI & society', ko: 'AI와 사회' },
} as const;

export type Tag = keyof typeof tags;
export const tagGroups = [
  { id: 'field', en: 'Field', ko: '분야' },
  { id: 'topic', en: 'Topic', ko: '주제' },
] as const;
