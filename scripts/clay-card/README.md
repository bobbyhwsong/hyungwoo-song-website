# 링크 미리보기 그림

메일이나 카톡으로 링크를 보낼 때 뜨는 1200×630 그림입니다. 문구는 `card.html`, 페이지별 제목과 설명은 `src/data/previews.ts`에 있습니다.

```sh
python scene.py /tmp/frames/card.png 1800 48        # 약 2분
```

`card.html?lang=ko&img=<장면 파일>`을 1200×630 크기 브라우저로 캡처해 `public/assets/card/`에 JPG로 저장합니다. Pretendard 글꼴이 설치돼 있어야 합니다. `/assets`는 1년 캐시라 그림을 바꾸면 파일 이름도 바꿉니다.
