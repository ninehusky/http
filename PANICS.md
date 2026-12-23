# Panic ledger

http 1.6.0: 59 proved, 1 moved to callers, 109 open (1 crashed fns; 4 failing preconditions; 541 other errors; run http16-s9, finished)

Generated from /home/user/http/PANICS.tsv on 2026-12-23. Statuses and the method are described in ledger.py.

## Awaiting sign-off

None.

## Functions Flux crashed on (unchecked)

- `http::header::map::{impl#2}::rebuild` at [src/header/map.rs:1847](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1847): Flux panicked at `crates/flux-refineck/src/type_env.rs:610:18`

## Progress

| run | date | proved | open | unchecked | moved to callers | trusted | crashed fns |
|---|---|---|---|---|---|---|---|
| http16-r3 | 2026-12-22 | 0 | 169 | 0 | 0 | 0 | 1 |
| http16-a1 | 2026-12-22 | 14 | 155 | 0 | 0 | 0 | 1 |
| http16-a2 | 2026-12-22 | 14 | 154 | 0 | 1 | 0 | 1 |
| http16-s9 | 2026-12-23 | 59 | 109 | 0 | 1 | 0 | 1 |

## Open sites by fan-in

Fan-in: functions of this crate that can reach the site through calls; callers: those that call its function directly. Approximate (see fanin.py).

| fan-in | callers | site | fn | kind |
|---|---|---|---|---|
| 19 | 1 | [src/header/map.rs:3769](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3769) | `index_mut` | index |
| 18 | 3 | [src/header/map.rs:1998](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1998) | `remove_extra_value` | index |
| 18 | 3 | [src/header/map.rs:2013](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2013) | `remove_extra_value` | unwrap/expect |
| 18 | 3 | [src/header/map.rs:2016](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2016) | `remove_extra_value` | index |
| 18 | 3 | [src/header/map.rs:2021](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2021) | `remove_extra_value` | unwrap/expect |
| 18 | 3 | [src/header/map.rs:2024](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2024) | `remove_extra_value` | index |
| 18 | 3 | [src/header/map.rs:2030](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2030) | `remove_extra_value` | index |
| 18 | 3 | [src/header/map.rs:2031](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2031) | `remove_extra_value` | index |
| 18 | 3 | [src/header/map.rs:2058](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2058) | `remove_extra_value` | index |
| 18 | 3 | [src/header/map.rs:2071](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2071) | `remove_extra_value` | unwrap/expect |
| 18 | 3 | [src/header/map.rs:2076](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2076) | `remove_extra_value` | index |
| 18 | 3 | [src/header/map.rs:2084](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2084) | `remove_extra_value` | unwrap/expect |
| 18 | 3 | [src/header/map.rs:2089](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2089) | `remove_extra_value` | index |
| 14 | 2 | [src/header/map.rs:1966](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1966) | `try_grow` | index |
| 14 | 2 | [src/header/map.rs:1975](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1975) | `try_grow` | overflow |
| 10 | 1 | [src/method.rs:359](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/method.rs#L359) | `as_str` | index |
| 10 | 6 | [src/uri/scheme.rs:65](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/scheme.rs#L65) | `as_str` | explicit panic |
| 8 | 3 | [src/header/map.rs:3006](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3006) | `try_insert` | index |
| 8 | 1 | [src/uri/path.rs:138](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/path.rs#L138) | `path` | index |
| 8 | 1 | [src/uri/path.rs:188](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/path.rs#L188) | `query` | index |
| 7 | 2 | [src/header/map.rs:3468](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3468) | `into_mut` | index |
| 6 | 2 | [src/header/map.rs:1171](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1171) | `value_iter` | index |
| 5 | 2 | [src/header/map.rs:1424](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1424) | `insert_occupied` | index |
| 5 | 2 | [src/header/map.rs:1428](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1428) | `insert_occupied` | index |
| 5 | 4 | [src/header/map.rs:1765](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1765) | `remove_found` | index |

## All sites

Links are pinned to commit cecce8b09b.

| status | site | fn | kind | fan-in | code | note |
|---|---|---|---|---|---|---|
| open | [src/extensions.rs:16](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/extensions.rs#L16) | `write` | explicit panic |  | `unreachable!("TypeId calls write_u64")` |  |
| open | [src/header/map.rs:358](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L358) | `?` | explicit panic | 1 | `PartialEq` |  |
| open | [src/header/map.rs:592](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L592) | `with_capacity` | unwrap/expect | 0 | `Self::try_with_capacity(capacity).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:787](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L787) | `reserve` | unwrap/expect | 1 | `self.try_reserve(additional) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:878](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L878) | `get2` | index | 2 | `[found]` |  |
| open | [src/header/map.rs:908](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L908) | `get_mut` | index | 0 | `[found]` |  |
| open | [src/header/map.rs:1171](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1171) | `value_iter` | index | 6 | `[idx]` |  |
| open | [src/header/map.rs:1196](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1196) | `value_iter_mut` | index | 2 | `[idx]` |  |
| open | [src/header/map.rs:1243](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1243) | `entry` | unwrap/expect | 0 | `key.try_entry(self).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:1283](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1283) | `try_entry2` | index | 4 | `$map.indices[$probe]` |  |
| open | [src/header/map.rs:1283](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1283) | `try_entry2` | index | 4 | `[$pos]` |  |
| open | [src/header/map.rs:1347](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1347) | `insert` | unwrap/expect | 0 | `self.try_insert(key, val).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:1396](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1396) | `try_insert2` | index | 2 | `[$pos]` |  |
| open | [src/header/map.rs:1408](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1408) | `try_insert2` | index | 2 | `self.indices[probe]` |  |
| open | [src/header/map.rs:1424](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1424) | `insert_occupied` | index | 5 | `[index]` |  |
| open | [src/header/map.rs:1428](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1428) | `insert_occupied` | index | 5 | `[index]` |  |
| open | [src/header/map.rs:1436](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1436) | `insert_occupied_mult` | index | 1 | `[index]` |  |
| open | [src/header/map.rs:1443](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1443) | `insert_occupied_mult` | index | 1 | `[index]` |  |
| open | [src/header/map.rs:1486](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1486) | `append` | unwrap/expect | 1 | `self.try_append(key, value) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:1535](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1535) | `try_append2` | index | 2 | `[$pos]` |  |
| open | [src/header/map.rs:1547](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1547) | `try_append2` | index | 2 | `self.indices[probe]` |  |
| open | [src/header/map.rs:1556](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1556) | `try_append2` | index | 2 | `[pos]` |  |
| open | [src/header/map.rs:1588](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1588) | `find` | index | 3 | `[i]` |  |
| open | [src/header/map.rs:1649](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1649) | `remove` | index | 0 | `[idx]` |  |
| open | [src/header/map.rs:1705](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1705) | `retain` | index | 0 | `[index]` |  |
| open | [src/header/map.rs:1706](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1706) | `retain` | unwrap/expect | 0 | `self .cold .as_mut() .expect("an entry with links has extra values")` |  |
| open | [src/header/map.rs:1710](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1710) | `retain` | index | 0 | `[extra_index]` |  |
| open | [src/header/map.rs:1726](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1726) | `retain` | index | 0 | `[index]` |  |
| open | [src/header/map.rs:1728](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1728) | `retain` | index | 0 | `[index]` |  |
| open | [src/header/map.rs:1731](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1731) | `retain` | index | 0 | `[index]` |  |
| open | [src/header/map.rs:1765](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1765) | `remove_found` | index | 5 | `self.indices[probe]` |  |
| open | [src/header/map.rs:1773](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1773) | `remove_found` | index | 5 | `self.indices[moved]` |  |
| open | [src/header/map.rs:1777](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1777) | `remove_found` | index | 5 | `[links.next]` |  |
| open | [src/header/map.rs:1778](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1778) | `remove_found` | index | 5 | `[links.tail]` |  |
| open | [src/header/map.rs:1791](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1791) | `remove_found` | index | 5 | `self.indices[last_probe]` |  |
| open | [src/header/map.rs:1966](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1966) | `try_grow` | index | 14 | `[first_ideal..]` |  |
| open | [src/header/map.rs:1975](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1975) | `try_grow` | overflow | 14 | `self.capacity() - self.entries.len()` |  |
| open | [src/header/map.rs:1998](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1998) | `remove_extra_value` | index | 18 | `[idx]` |  |
| open | [src/header/map.rs:2013](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2013) | `remove_extra_value` | unwrap/expect | 18 | `raw_links[prev].as_mut().unwrap()` |  |
| open | [src/header/map.rs:2016](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2016) | `remove_extra_value` | index | 18 | `[next]` |  |
| open | [src/header/map.rs:2021](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2021) | `remove_extra_value` | unwrap/expect | 18 | `raw_links[next].as_mut().unwrap()` |  |
| open | [src/header/map.rs:2024](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2024) | `remove_extra_value` | index | 18 | `[prev]` |  |
| open | [src/header/map.rs:2030](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2030) | `remove_extra_value` | index | 18 | `[prev]` |  |
| open | [src/header/map.rs:2031](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2031) | `remove_extra_value` | index | 18 | `[next]` |  |
| open | [src/header/map.rs:2058](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2058) | `remove_extra_value` | index | 18 | `[idx]` |  |
| open | [src/header/map.rs:2071](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2071) | `remove_extra_value` | unwrap/expect | 18 | `raw_links[entry_idx].as_mut().unwrap()` |  |
| open | [src/header/map.rs:2076](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2076) | `remove_extra_value` | index | 18 | `[extra_idx]` |  |
| open | [src/header/map.rs:2084](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2084) | `remove_extra_value` | unwrap/expect | 18 | `raw_links[entry_idx].as_mut().unwrap()` |  |
| open | [src/header/map.rs:2089](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2089) | `remove_extra_value` | index | 18 | `[extra_idx]` |  |
| open | [src/header/map.rs:2313](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2313) | `extend` | explicit panic | 0 | `panic!("expected a header name, but got None")` |  |
| open | [src/header/map.rs:2318](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2318) | `extend` | unwrap/expect | 0 | `self.try_entry2(key).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:2406](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2406) | `index` | explicit panic | 0 | `panic!("no entry found for key {:?}", index.as_str())` |  |
| open | [src/header/map.rs:2449](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2449) | `append_value` | index | 5 | `[links.tail]` |  |
| open | [src/header/map.rs:2510](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2510) | `size_hint` | overflow | 2 | `map.entries.len() - self.entry` |  |
| open | [src/header/map.rs:2600](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2600) | `size_hint` | overflow | 1 | `self.entries_len - self.entry` |  |
| open | [src/header/map.rs:2725](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2725) | `size_hint` | overflow | 0 | `self.len - self.idx` |  |
| open | [src/header/map.rs:2776](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2776) | `or_insert` | unwrap/expect | 0 | `self.or_try_insert(default) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:2857](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2857) | `or_insert_with` | unwrap/expect | 3 | `self.or_try_insert_with(default) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:2980](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2980) | `insert` | unwrap/expect | 0 | `self.try_insert(value).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:3006](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3006) | `try_insert` | index | 8 | `[index]` |  |
| open | [src/header/map.rs:3028](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3028) | `insert_entry` | unwrap/expect | 1 | `self.try_insert_entry(value) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:3187](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3187) | `next_back` | index | 0 | `[self.index]` |  |
| open | [src/header/map.rs:3190](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3190) | `next_back` | index | 0 | `self.map.extra_values()[idx]` |  |
| open | [src/header/map.rs:3390](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3390) | `key` | index | 1 | `[self.index]` |  |
| open | [src/header/map.rs:3417](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3417) | `get` | index | 0 | `[self.index]` |  |
| open | [src/header/map.rs:3441](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3441) | `get_mut` | index | 0 | `[self.index]` |  |
| open | [src/header/map.rs:3468](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3468) | `into_mut` | index | 7 | `[self.index]` |  |
| open | [src/header/map.rs:3544](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3544) | `append` | index | 1 | `[idx]` |  |
| open | [src/header/map.rs:3596](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3596) | `remove_entry` | index | 1 | `[self.index]` |  |
| open | [src/header/map.rs:3611](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3611) | `remove_entry_mult` | index | 0 | `[self.index]` |  |
| open | [src/header/map.rs:3762](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3762) | `index` | index | 0 | `(*self.0)[idx]` |  |
| open | [src/header/map.rs:3769](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3769) | `index_mut` | index | 19 | `(*self.0)[idx]` |  |
| open | [src/header/name.rs:43](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/name.rs#L43) | `?` | explicit panic | 0 | `PartialEq` |  |
| open | [src/header/name.rs:1260](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/name.rs#L1260) | `from_static` | explicit panic | 0 | `panic!("HeaderName::from_static with invalid bytes")` |  |
| open | [src/header/name.rs:1528](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/name.rs#L1528) | `from_static` | unwrap/expect | 4 | `parse_hdr(hdr.as_bytes(), &mut buf, &HEADER_CHARS).expect("static str is invalid` |  |
| open | [src/header/value.rs:66](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/value.rs#L66) | `from_static` | explicit panic | 0 | `panic!("HeaderValue::from_static with invalid bytes")` |  |
| open | [src/header/value.rs:167](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/value.rs#L167) | `from_maybe_shared` | unwrap/expect |  | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/header/value.rs:167](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/value.rs#L167) | `from_maybe_shared` | unwrap/expect |  | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/header/value.rs:197](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/value.rs#L197) | `from_maybe_shared_unchecked` | unwrap/expect |  | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/header/value.rs:197](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/value.rs#L197) | `from_maybe_shared_unchecked` | unwrap/expect |  | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/method.rs:359](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/method.rs#L359) | `as_str` | index | 10 | `[..*len as usize]` |  |
| open | [src/status.rs:135](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/status.rs#L135) | `as_str` | overflow | 0 | `(self.0.get() - 100)` |  |
| open | [src/uri/authority.rs:66](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/authority.rs#L66) | `from_static` | explicit panic | 0 | `panic!("static str is not valid authority")` |  |
| open | [src/uri/authority.rs:78](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/authority.rs#L78) | `from_maybe_shared` | unwrap/expect |  | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/authority.rs:78](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/authority.rs#L78) | `from_maybe_shared` | unwrap/expect |  | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/authority.rs:183](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/authority.rs#L183) | `port` | index | 3 | `[i + 1..]` |  |
| open | [src/uri/authority.rs:429](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/authority.rs#L429) | `host` | unwrap/expect | 2 | `auth .rsplit('@') .next() .expect("split always has at least 1 item");` |  |
| open | [src/uri/authority.rs:434](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/authority.rs#L434) | `host` | index | 2 | `host_port.as_bytes()[0]` |  |
| open | [src/uri/authority.rs:435](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/authority.rs#L435) | `host` | unwrap/expect | 2 | `host_port .find(']') .expect("parsing should validate brackets");` |  |
| open | [src/uri/authority.rs:439](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/authority.rs#L439) | `host` | index | 2 | `[0..i + 1]` |  |
| open | [src/uri/authority.rs:441](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/authority.rs#L441) | `host` | unwrap/expect | 2 | `host_port .split(':') .next() .expect("split always has at least 1 item")` |  |
| open | [src/uri/mod.rs:285](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/mod.rs#L285) | `from_maybe_shared` | unwrap/expect |  | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/mod.rs:285](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/mod.rs#L285) | `from_maybe_shared` | unwrap/expect |  | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/mod.rs:304](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/mod.rs#L304) | `from_shared` | index | 4 | `s[0]` |  |
| open | [src/uri/mod.rs:332](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/mod.rs#L332) | `from_shared` | index | 4 | `s[0]` |  |
| open | [src/uri/mod.rs:365](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/mod.rs#L365) | `from_static` | explicit panic | 0 | `panic!("static str is not valid URI: {}", e)` |  |
| open | [src/uri/mod.rs:963](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/mod.rs#L963) | `eq` | index | 4 | `[..path.len()]` |  |
| open | [src/uri/mod.rs:970](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/mod.rs#L970) | `eq` | index | 4 | `[path.len()..]` |  |
| open | [src/uri/mod.rs:988](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/mod.rs#L988) | `eq` | index | 4 | `[..query.len()]` |  |
| open | [src/uri/mod.rs:992](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/mod.rs#L992) | `eq` | index | 4 | `[query.len()..]` |  |
| open | [src/uri/path.rs:71](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/path.rs#L71) | `from_static` | explicit panic | 0 | `panic!("static str is not valid path")` |  |
| open | [src/uri/path.rs:83](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/path.rs#L83) | `from_maybe_shared` | unwrap/expect |  | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/path.rs:83](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/path.rs#L83) | `from_maybe_shared` | unwrap/expect |  | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/path.rs:138](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/path.rs#L138) | `path` | index | 8 | `[..self.query as usize]` |  |
| open | [src/uri/path.rs:188](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/path.rs#L188) | `query` | index | 8 | `[i as usize..]` |  |
| open | [src/uri/path.rs:280](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/path.rs#L280) | `fmt` | index | 0 | `self.data.as_bytes()[0]` |  |
| open | [src/uri/scheme.rs:65](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/scheme.rs#L65) | `as_str` | explicit panic | 10 | `unreachable!()` |  |
| open | [src/uri/scheme.rs:136](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/scheme.rs#L136) | `eq` | explicit panic | 5 | `unreachable!()` |  |
| open | [src/version.rs:72](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/version.rs#L72) | `fmt` | explicit panic | 0 | `unreachable!()` |  |
| moved to callers | [src/method.rs:435](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/method.rs#L435) | `write_checked` | index | 6 | `dst[i]` | 1 failing; requires src.len() <= dst.len(); AllocatedExtension::new fails it until vec![0; n] has a length spec |
| proved | [src/header/map.rs:878](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L878) | `get2` | index | 2 | `[found]` |  |
| proved | [src/header/map.rs:908](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L908) | `get_mut` | index | 0 | `[found]` |  |
| proved | [src/header/map.rs:1149](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1149) | `drain` | index | 0 | `[..]` |  |
| proved | [src/header/map.rs:1171](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1171) | `value_iter` | index | 6 | `[idx]` |  |
| proved | [src/header/map.rs:1196](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1196) | `value_iter_mut` | index | 2 | `[idx]` |  |
| proved | [src/header/map.rs:1283](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1283) | `try_entry2` | index | 4 | `[$pos]` |  |
| proved | [src/header/map.rs:1396](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1396) | `try_insert2` | index | 2 | `[$pos]` |  |
| proved | [src/header/map.rs:1424](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1424) | `insert_occupied` | index | 5 | `[index]` |  |
| proved | [src/header/map.rs:1428](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1428) | `insert_occupied` | index | 5 | `[index]` |  |
| proved | [src/header/map.rs:1436](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1436) | `insert_occupied_mult` | index | 1 | `[index]` |  |
| proved | [src/header/map.rs:1443](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1443) | `insert_occupied_mult` | index | 1 | `[index]` |  |
| proved | [src/header/map.rs:1535](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1535) | `try_append2` | index | 2 | `[$pos]` |  |
| proved | [src/header/map.rs:1556](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1556) | `try_append2` | index | 2 | `[pos]` |  |
| proved | [src/header/map.rs:1588](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1588) | `find` | index | 3 | `[i]` |  |
| proved | [src/header/map.rs:1649](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1649) | `remove` | index | 0 | `[idx]` |  |
| proved | [src/header/map.rs:1699](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1699) | `retain` | index | 0 | `[index]` |  |
| proved | [src/header/map.rs:1703](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1703) | `retain` | index | 0 | `[index]` |  |
| proved | [src/header/map.rs:1705](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1705) | `retain` | index | 0 | `[index]` |  |
| proved | [src/header/map.rs:1705](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1705) | `retain` | index | 0 | `[index]` |  |
| proved | [src/header/map.rs:1710](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1710) | `retain` | index | 0 | `[extra_index]` |  |
| proved | [src/header/map.rs:1731](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1731) | `retain` | index | 0 | `[index]` |  |
| proved | [src/header/map.rs:1731](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1731) | `retain` | index | 0 | `[index]` |  |
| proved | [src/header/map.rs:1777](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1777) | `remove_found` | index | 5 | `[links.next]` |  |
| proved | [src/header/map.rs:1778](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1778) | `remove_found` | index | 5 | `[links.tail]` |  |
| proved | [src/header/map.rs:1982](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1982) | `raw_links` | index | 15 | `[..]` |  |
| proved | [src/header/map.rs:1998](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L1998) | `remove_extra_value` | index | 18 | `[idx]` |  |
| proved | [src/header/map.rs:2016](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2016) | `remove_extra_value` | index | 18 | `[next]` |  |
| proved | [src/header/map.rs:2030](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2030) | `remove_extra_value` | index | 18 | `[prev]` |  |
| proved | [src/header/map.rs:2030](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2030) | `remove_extra_value` | index | 18 | `[prev]` |  |
| proved | [src/header/map.rs:2031](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2031) | `remove_extra_value` | index | 18 | `[next]` |  |
| proved | [src/header/map.rs:2058](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2058) | `remove_extra_value` | index | 18 | `[idx]` |  |
| proved | [src/header/map.rs:2076](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2076) | `remove_extra_value` | index | 18 | `[extra_idx]` |  |
| proved | [src/header/map.rs:2089](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2089) | `remove_extra_value` | index | 18 | `[extra_idx]` |  |
| proved | [src/header/map.rs:2449](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L2449) | `append_value` | index | 5 | `[links.tail]` |  |
| proved | [src/header/map.rs:3006](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3006) | `try_insert` | index | 8 | `[index]` |  |
| proved | [src/header/map.rs:3187](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3187) | `next_back` | index | 0 | `[self.index]` |  |
| proved | [src/header/map.rs:3390](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3390) | `key` | index | 1 | `[self.index]` |  |
| proved | [src/header/map.rs:3417](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3417) | `get` | index | 0 | `[self.index]` |  |
| proved | [src/header/map.rs:3441](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3441) | `get_mut` | index | 0 | `[self.index]` |  |
| proved | [src/header/map.rs:3468](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3468) | `into_mut` | index | 7 | `[self.index]` |  |
| proved | [src/header/map.rs:3544](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3544) | `append` | index | 1 | `[idx]` |  |
| proved | [src/header/map.rs:3596](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3596) | `remove_entry` | index | 1 | `[self.index]` |  |
| proved | [src/header/map.rs:3611](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/map.rs#L3611) | `remove_entry_mult` | index | 0 | `[self.index]` |  |
| proved | [src/header/name.rs:1084](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/name.rs#L1084) | `parse_hdr` | index | 13 | `table[*index as usize]` |  |
| proved | [src/header/name.rs:1086](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/name.rs#L1086) | `parse_hdr` | index | 13 | `[0..len]` |  |
| proved | [src/header/name.rs:1099](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/name.rs#L1099) | `parse_hdr` | index | 13 | `table[b as usize]` |  |
| proved | [src/header/name.rs:1138](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/name.rs#L1138) | `from_bytes` | index | 3 | `HEADER_CHARS[*b as usize]` |  |
| proved | [src/header/name.rs:1190](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/name.rs#L1190) | `from_lowercase` | index | 0 | `HEADER_CHARS_H2[b as usize]` |  |
| proved | [src/header/name.rs:1253](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/name.rs#L1253) | `from_static` | index | 0 | `HEADER_CHARS_H2[name_bytes[i] as usize]` |  |
| proved | [src/header/name.rs:1556](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/name.rs#L1556) | `from` | index | 0 | `HEADER_CHARS[*b as usize]` |  |
| proved | [src/header/name.rs:1614](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/name.rs#L1614) | `hash` | index | 0 | `HEADER_CHARS[b as usize]` |  |
| proved | [src/header/name.rs:1630](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/header/name.rs#L1630) | `eq_ignore_ascii_case` | index | 33 | `HEADER_CHARS[*b as usize]` |  |
| proved | [src/method.rs:359](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/method.rs#L359) | `as_str` | index | 10 | `[..*len as usize]` |  |
| proved | [src/method.rs:429](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/method.rs#L429) | `write_checked` | index |  | `METHOD_CHARS[b as usize]` |  |
| proved | [src/uri/authority.rs:514](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/authority.rs#L514) | `validate_authority_bytes` | index | 14 | `AUTHORITY_MAP[b as usize]` |  |
| proved | [src/uri/path.rs:495](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/path.rs#L495) | `scan_path_and_query` | index | 11 | `PATH_MAP[bytes[i] as usize]` |  |
| proved | [src/uri/path.rs:518](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/path.rs#L518) | `scan_path_and_query` | index | 11 | `QUERY_MAP[bytes[i] as usize]` |  |
| proved | [src/uri/scheme.rs:249](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/scheme.rs#L249) | `parse_exact` | index | 2 | `SCHEME_CHARS[b as usize]` |  |
| proved | [src/uri/scheme.rs:286](https://github.com/ninehusky/http/blob/cecce8b09bbfc3acaff8f1db0dccf61fd794d6fb/src/uri/scheme.rs#L286) | `parse` | index | 6 | `SCHEME_CHARS[b as usize]` |  |
