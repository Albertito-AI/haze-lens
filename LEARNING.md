# Which region had the highest reading?

**A 15-minute exercise in reading environmental records**

A picture editor wants a single caption for a map of Singapore. “The east had the highest reading at four o’clock. We know because the marker is right there.” Your task is to decide which words the evidence can carry.

Use the [National Environment Agency readings captured on 26 November 2026](data/archive/2026-11-26T08-26-55-255Z.json). This file fixes the evidence for the exercise even if the map is refreshed. No software or live data feed is required.

## Write the caption first

1. Search the file for `pm25_one_hourly` and `psi_twenty_four_hourly`. Find the largest value in each group. Write a caption of at most 45 words giving the region, measure, period and value for each.
2. Find `timestamp`, `updatedTimestamp` and `captured_at`. Put all three on a Singapore clock. The suffix `Z` means UTC and Singapore is eight hours ahead. How long after the observation was the capture recorded? How much of that interval followed the provider update?
3. The editor now wants the caption to name the station and say how long officials waited before responding. Decide what to keep. Identify the additional record you would seek for each disputed claim.

## Compare your work

A defensible caption reads as follows.

> At 16:00 Singapore time on 26 November 2026, the south recorded the highest one-hour PM2.5 concentration of the five regions, at 10 micrograms per cubic metre. The east recorded the highest 24-hour Pollutant Standards Index, at 36.

The rankings cross. The east recorded 5 micrograms per cubic metre on the first measure and the south recorded 26 on the second. Subtracting 10 from 36 would mix a concentration with an index. In the archive, `pm25_twenty_four_hourly` is yet another series.

| Event | Singapore time on 26 November | Elapsed since observation |
| --- | --- | --- |
| Observation for both products | 16:00:00 | 0 |
| Provider update for both | 16:15:33 | 15 minutes 33 seconds |
| Capture after both requests completed | 16:26:55.255 | 26 minutes 55.255 seconds |

The last interval, **11 minutes 22.255 seconds**, runs from the provider update to the recorded capture. The archive gives no time for an official response. It also leaves open when a particular official first saw a reading.

The coordinates are stored as `labelLocation`. A claim about a station needs an instrument identifier and a record linking it to that observation. A claim about a response needs a dated decision or action and a defensible starting event. Leave both claims out of this caption.

## Try a different question

A researcher asks whether the highest one-hour concentration persisted throughout the afternoon. Draft a request for the missing evidence before opening the [research ledger template](research-ledger.template.json).

**Check your request.** Define the afternoon hours and region, then ask for the same hourly series for all five regions at each chosen time, with gaps and revisions identified. One snapshot can establish the ranking at its observation time. It cannot show how long that ranking lasted.

[Return to Haze Lens and its source notes](README.md)
