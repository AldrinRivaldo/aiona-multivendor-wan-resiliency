# OSPF failover evidence

Each row links the original terminal screenshots for a 350-probe run. Sequence numbers start at zero. The recovery column gives the first successful reply after the gap.

|Scenario|Trial|First failure|Recovery|Replies|Estimated gap|Captures|
|---|---:|---:|---:|---:|---:|---|
|suspend|1|63|66|347|0.6 s|[transition](suspend/trial-01-transition.webp) · [results](suspend/trial-01-results.webp)|
|suspend|2|52|59|343|1.4 s|[transition](suspend/trial-02-transition.webp) · [results](suspend/trial-02-results.webp)|
|suspend|3|49|56|343|1.4 s|[transition](suspend/trial-03-transition.webp) · [results](suspend/trial-03-results.webp)|
|suspend|4|53|60|343|1.4 s|[transition](suspend/trial-04-transition.webp) · [results](suspend/trial-04-results.webp)|
|suspend|5|51|56|345|1.0 s|[transition](suspend/trial-05-transition.webp) · [results](suspend/trial-05-results.webp)|
|silent|1|53|229|174|35.2 s|[start](silent/trial-01-start.webp) · [recovery](silent/trial-01-recovery.webp) · [results](silent/trial-01-results.webp)|
|silent|2|64|252|162|37.6 s|[start](silent/trial-02-start.webp) · [recovery](silent/trial-02-recovery.webp) · [results](silent/trial-02-results.webp)|
|silent|3|52|208|194|31.2 s|[start](silent/trial-03-start.webp) · [recovery](silent/trial-03-recovery.webp) · [results](silent/trial-03-results.webp)|
|silent|4|52|209|193|31.4 s|[start](silent/trial-04-start.webp) · [recovery](silent/trial-04-recovery.webp) · [results](silent/trial-04-results.webp)|
|silent|5|52|235|167|36.6 s|[start](silent/trial-05-start.webp) · [recovery](silent/trial-05-recovery.webp) · [results](silent/trial-05-results.webp)|

[Failback verification](failback-verification.webp) shows the restored route through ether3 and a one-hop traceroute to Bandung.

[Trial data](../../analysis/trials.csv) · [Measurement method](../../analysis/README.md)
