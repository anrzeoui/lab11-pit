#!/usr/bin/env bash
source "$(dirname "$0")/_common.sh"
require_file docs/survivors-start.md
verify_source_original
cp docs/survivors-start.md docs/part-A-classification.md
cat >> docs/part-A-classification.md <<'EOF'

### Ангиллын арга

`SURVIVED` гэдэг нь тухайн тестийн багц мутантын өөрчлөлтийг илрүүлээгүйг
илэрхийлнэ. Эхлээд буцах утгыг яг таг шалгадаг тест байгаа эсэх,
дараа нь зааг утгын тест байгаа эсэхийг шалгана. **Equivalent** гэдэг
дүгнэлтийг зөвхөн ямар ч оролтод ажиглагдах зан төлөв өөрчлөгдөхгүйг
үндэслэж нотолсон үед хэрэглэнэ. Дээрх хүснэгтийн ангилал нь автоматаар
гаргасан **урьдчилсан санал**, эцсийн дүгнэлтийг суралцагч өөрөө
нягтлах ёстой.
EOF
printf '\nA table prepared at docs/part-A-classification.md\n'
printf 'Review every SURVIVED row and edit provisional classifications before committing.\n'
printf 'git add docs/part-A-classification.md && git commit -m "docs(A): classify baseline surviving mutations"\n'
