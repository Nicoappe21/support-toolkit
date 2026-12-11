#!/bin/bash
# Daily summary of a log file
file="${1:-logs/app.log}"

echo "Summary for $file"
echo "-----------------------"
for level in INFO WARN ERROR; do
  n=$(grep -c "$level" "$file")
  echo "$level: $n"
done
echo "Declines (code not 00):"
grep "mti=0100" "$file" | grep -v "code=00" | grep -o "txn=[A-Z0-9]* .*code=[0-9]*" | awk '{print $1, $NF}'

