# 점토 인형 프로필

`ClayPortrait.astro`가 쓰는 그림을 만드는 스크립트입니다. 사이트 빌드에는 필요 없습니다.

```sh
pip install bpy scikit-image pillow
python me.py /tmp/me 420 16 preview      # 시안 4장
python me.py /tmp/frames 420 24 0/1      # 전체 100장 (두 개로 나누려면 0/2, 1/2)
python sheet.py /tmp/frames ../../public/assets/clay
```
