# zabbixSync
Synchronize multiple zabbix instances


# Recipe step by step

1. Criar host espelho
Exemplo: Host name: Mirror-Host01

2. Criar item Trapper
Type: Zabbix trapper
Key: remote.problem
Data type: Numeric (unsigned)

3. Criar trigger
Expression: {Mirror-Host01:remote.problem.last()}=1
Name: Remote problem detected
Legend: Problem = 1 OK = 0

