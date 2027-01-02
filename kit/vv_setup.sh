#!/bin/bash
# VOICEVOX CORE をクラウドのワークスペースに用意する（アプリ操作・PC不要）。
# 依頼者が 2027-01-02 に VOICEVOX 音声モデル利用規約・VOICEVOX ONNX Runtime 利用規約に同意済み。
set -e
D=${VV_DIR:-$HOME/vv}; mkdir -p $D && cd $D
V=0.16.2; G=https://github.com/VOICEVOX
[ -f core.whl ] || curl -sfL -o core.whl $G/voicevox_core/releases/download/$V/voicevox_core-$V-cp310-abi3-manylinux_2_34_x86_64.whl
cp -n core.whl voicevox_core-$V-cp310-abi3-manylinux_2_34_x86_64.whl 2>/dev/null || true
pip install --break-system-packages -q voicevox_core-$V-cp310-abi3-manylinux_2_34_x86_64.whl soundfile numpy
[ -d ort ] || { curl -sfL -o ort.tgz $G/onnxruntime-builder/releases/download/voicevox_onnxruntime-1.17.3/voicevox_onnxruntime-linux-x64-1.17.3.tgz; mkdir ort; tar xzf ort.tgz -C ort; }
[ -d open_jtalk_dic_utf_8-1.11 ] || { curl -sfL -o dic.tgz https://github.com/r9y9/open_jtalk/releases/download/v1.11.1/open_jtalk_dic_utf_8-1.11.tar.gz; tar xzf dic.tgz; }
mkdir -p vvm; [ -f vvm/0.vvm ] || curl -sfL -o vvm/0.vvm $G/voicevox_vvm/releases/download/0.16.2/0.vvm
echo "VOICEVOX CORE ready in $D"
