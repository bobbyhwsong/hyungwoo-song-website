# 나무 아래 친구들의 인사

홈 접근성 그림에서 사람과 동물을 누르면 나오는 인사(`ClayFriends.astro`)를 만드는 스크립트입니다. 사이트 빌드에는 필요 없습니다.

```sh
pip install bpy scikit-image pillow
python friends.py /tmp/frames 1400 64 0/2 & python friends.py /tmp/frames 1400 64 1/2
python pack.py /tmp/frames ../.. friends
```

- 한 친구만 다시 만들려면 이름을 뒤에 붙입니다. 예: `python friends.py /tmp/frames 1400 64 0/1 signer`
- 수어는 한국수어 "안녕하세요"입니다. 오른 손바닥으로 왼팔을 쓸어내린 다음, 두 주먹을 가슴 앞에서 아래로 내립니다.
- 고양이는 호감을 보일 때 하는 행동입니다. 꼬리를 똑바로 세우고 천천히 눈을 깜빡입니다.
- 갈림길 그림(`ClayPaths.astro`)은 `../clay-paths/paths.py`로 낱장을 만들고 `pack.py /tmp/frames ../.. paths`로 묶습니다. 렌더 샘플은 40, 두 개로 나눠 약 15분입니다.
