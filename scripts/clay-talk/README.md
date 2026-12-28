# 사람과 AI의 대화

홈 대화형 AI 그림(`ClayTalk.astro`)을 만드는 스크립트입니다. 사이트 빌드에는 필요 없습니다.

```sh
pip install bpy scikit-image pillow
python talk.py /tmp/frames 1400 96 0/1 base
python talk.py /tmp/frames 1400 40 0/2 history game shop & python talk.py /tmp/frames 1400 40 1/2 history game shop
python ../clay-friends/pack.py /tmp/frames ../.. talk
```

- 역사 수업(신사 모자 로봇), 야구 관람(야구 모자 로봇), 쇼핑(사용자를 닮은 로봇) 세 쌍입니다. 형우 님이 그린 연구 그림의 "대화형 AI"를 따랐습니다.
- `pack.py`는 `base.png`로 `public/assets/research/conversation-scene.webp`도 만듭니다.
