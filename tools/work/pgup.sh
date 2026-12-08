#!/bin/sh
psql -h /tmp/pg18 -U postgres -At -c "select 1" >/dev/null 2>&1 && exit 0
rm -f /tmp/pg18/data/postmaster.pid
su postgres -c "/opt/pg18/bin/pg_ctl -D /tmp/pg18/data -l /tmp/pg18/log -o '-k /tmp/pg18' start" >/dev/null
sleep 3
