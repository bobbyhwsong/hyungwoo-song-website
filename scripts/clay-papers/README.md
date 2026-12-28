# 논문 설명용 점토 그림

그림이 없던 CHI EA '26 논문 다섯 편의 작은 그림입니다. 논문 Figure나 실험 결과가 아니어서 사이트에 "설명용 그림"이라고 표시합니다. 사이트 빌드에는 필요 없습니다.

```sh
pip install bpy scikit-image pillow
for n in deletion reading nurses companion control; do python papers.py /tmp/frames 720 48 $n; done
python pack.py /tmp/frames ../../public/assets/research
```
