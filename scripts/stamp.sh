#!/bin/sh
# nastaví v index.html nové číslo verze (spouštět před každým commitem webu)
id=$(date -u +%Y%m%d%H%M%S)
sed -i "s/<meta name=\"build\" content=\"[^\"]*\">/<meta name=\"build\" content=\"$id\">/" index.html
echo $id
