# Wazuh

Wazuh matches logs against CDB lists in `key:value` format. `cti-forecast-wazuh.sh` downloads the IPv4 blocklist and converts it.

1. Copy the script to `/usr/local/bin/cti-forecast-wazuh.sh` and make it executable.
2. Run it once, then daily with cron (see the comment at the top of the script).
3. Declare the list in `/var/ossec/etc/ossec.conf`, inside the `<ruleset>` section:
   ```xml
   <list>etc/lists/cti-forecast-ip</list>
   ```
4. Add the rule from [`local_rules.xml`](local_rules.xml) to `/var/ossec/etc/rules/local_rules.xml`.

Rule ID 100900 is only an example: change it if it is already used.

Requires a Pro or Business plan.
