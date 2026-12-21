# Panic ledger

http 1.6.0: 113 open (9 crashed fns; 1 failing preconditions; 571 other errors; run http16-r1, finished)

Generated from PANICS.tsv on 2026-12-21. Statuses and the method are described in ledger.py.

## Awaiting sign-off

None.

## Functions Flux crashed on (unchecked)

- `http::header::map::{impl#2}::try_insert2` at [src/header/map.rs:1389](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1389): Flux panicked at `crates/flux-refineck/src/type_env.rs:508:21`
- `http::header::map::{impl#2}::try_append2` at [src/header/map.rs:1528](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1528): Flux panicked at `crates/flux-refineck/src/type_env.rs:508:21`
- `http::header::map::{impl#2}::rebuild` at [src/header/map.rs:1847](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1847): Flux panicked at `crates/flux-refineck/src/type_env.rs:610:18`
- `http::header::map::{impl#18}::next_unsafe` at [src/header/map.rs:2531](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2531): Flux panicked at `crates/flux-refineck/src/type_env/place_ty.rs:496:18`
- `http::header::map::{impl#45}::next_back` at [src/header/map.rs:3268](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L3268): Flux panicked at `crates/flux-refineck/src/type_env/place_ty.rs:496:18`
- `http::header::map::{impl#63}::index` at [src/header/map.rs:3758](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L3758): Flux panicked at `crates/flux-refineck/src/type_env/place_ty.rs:496:18`
- `http::header::map::{impl#64}::index_mut` at [src/header/map.rs:3764](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L3764): Flux panicked at `crates/flux-refineck/src/type_env/place_ty.rs:496:18`
- `http::request::{impl#9}::clone` at [src/request.rs:161](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/request.rs#L161): Flux panicked at `crates/flux-middle/src/builtin_assoc_refts.rs:164:13`
- `http::response::{impl#9}::clone` at [src/response.rs:183](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/response.rs#L183): Flux panicked at `crates/flux-middle/src/builtin_assoc_refts.rs:164:13`

## All sites

Links are pinned to commit 6e1c020e9f.

| status | site | fn | kind | code | note |
|---|---|---|---|---|---|
| open | [src/extensions.rs:16](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/extensions.rs#L16) | `write` | explicit panic | `unreachable!("TypeId calls write_u64")` |  |
| open | [src/header/map.rs:358](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L358) | `?` | explicit panic | `PartialEq` |  |
| open | [src/header/map.rs:592](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L592) | `with_capacity` | unwrap/expect | `Self::try_with_capacity(capacity).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:787](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L787) | `reserve` | unwrap/expect | `self.try_reserve(additional) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:878](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L878) | `get2` | index | `[found]` |  |
| open | [src/header/map.rs:908](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L908) | `get_mut` | index | `[found]` |  |
| open | [src/header/map.rs:1171](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1171) | `value_iter` | index | `[idx]` |  |
| open | [src/header/map.rs:1196](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1196) | `value_iter_mut` | index | `[idx]` |  |
| open | [src/header/map.rs:1243](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1243) | `entry` | unwrap/expect | `key.try_entry(self).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:1283](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1283) | `try_entry2` | index | `$map.indices[$probe]` |  |
| open | [src/header/map.rs:1283](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1283) | `try_entry2` | index | `[$pos]` |  |
| open | [src/header/map.rs:1347](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1347) | `insert` | unwrap/expect | `self.try_insert(key, val).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:1424](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1424) | `insert_occupied` | index | `[index]` |  |
| open | [src/header/map.rs:1428](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1428) | `insert_occupied` | index | `[index]` |  |
| open | [src/header/map.rs:1436](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1436) | `insert_occupied_mult` | index | `[index]` |  |
| open | [src/header/map.rs:1443](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1443) | `insert_occupied_mult` | index | `[index]` |  |
| open | [src/header/map.rs:1486](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1486) | `append` | unwrap/expect | `self.try_append(key, value) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:1588](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1588) | `find` | index | `[i]` |  |
| open | [src/header/map.rs:1649](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1649) | `remove` | index | `[idx]` |  |
| open | [src/header/map.rs:1705](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1705) | `retain` | index | `[index]` |  |
| open | [src/header/map.rs:1706](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1706) | `retain` | unwrap/expect | `self .cold .as_mut() .expect("an entry with links has extra values")` |  |
| open | [src/header/map.rs:1710](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1710) | `retain` | index | `[extra_index]` |  |
| open | [src/header/map.rs:1726](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1726) | `retain` | index | `[index]` |  |
| open | [src/header/map.rs:1728](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1728) | `retain` | index | `[index]` |  |
| open | [src/header/map.rs:1731](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1731) | `retain` | index | `[index]` |  |
| open | [src/header/map.rs:1765](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1765) | `remove_found` | index | `self.indices[probe]` |  |
| open | [src/header/map.rs:1773](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1773) | `remove_found` | index | `self.indices[moved]` |  |
| open | [src/header/map.rs:1777](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1777) | `remove_found` | index | `[links.next]` |  |
| open | [src/header/map.rs:1778](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1778) | `remove_found` | index | `[links.tail]` |  |
| open | [src/header/map.rs:1791](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1791) | `remove_found` | index | `self.indices[last_probe]` |  |
| open | [src/header/map.rs:1966](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1966) | `try_grow` | index | `[first_ideal..]` |  |
| open | [src/header/map.rs:1975](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1975) | `try_grow` | overflow | `self.capacity() - self.entries.len()` |  |
| open | [src/header/map.rs:1998](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L1998) | `remove_extra_value` | index | `[idx]` |  |
| open | [src/header/map.rs:2013](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2013) | `remove_extra_value` | unwrap/expect | `raw_links[prev].as_mut().unwrap()` |  |
| open | [src/header/map.rs:2016](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2016) | `remove_extra_value` | index | `[next]` |  |
| open | [src/header/map.rs:2021](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2021) | `remove_extra_value` | unwrap/expect | `raw_links[next].as_mut().unwrap()` |  |
| open | [src/header/map.rs:2024](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2024) | `remove_extra_value` | index | `[prev]` |  |
| open | [src/header/map.rs:2030](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2030) | `remove_extra_value` | index | `[prev]` |  |
| open | [src/header/map.rs:2031](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2031) | `remove_extra_value` | index | `[next]` |  |
| open | [src/header/map.rs:2058](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2058) | `remove_extra_value` | index | `[idx]` |  |
| open | [src/header/map.rs:2071](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2071) | `remove_extra_value` | unwrap/expect | `raw_links[entry_idx].as_mut().unwrap()` |  |
| open | [src/header/map.rs:2076](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2076) | `remove_extra_value` | index | `[extra_idx]` |  |
| open | [src/header/map.rs:2084](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2084) | `remove_extra_value` | unwrap/expect | `raw_links[entry_idx].as_mut().unwrap()` |  |
| open | [src/header/map.rs:2089](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2089) | `remove_extra_value` | index | `[extra_idx]` |  |
| open | [src/header/map.rs:2313](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2313) | `extend` | explicit panic | `panic!("expected a header name, but got None")` |  |
| open | [src/header/map.rs:2318](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2318) | `extend` | unwrap/expect | `self.try_entry2(key).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:2406](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2406) | `index` | explicit panic | `panic!("no entry found for key {:?}", index.as_str())` |  |
| open | [src/header/map.rs:2449](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2449) | `append_value` | index | `[links.tail]` |  |
| open | [src/header/map.rs:2510](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2510) | `size_hint` | overflow | `map.entries.len() - self.entry` |  |
| open | [src/header/map.rs:2599](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2599) | `size_hint` | overflow | `self.entries_len - self.entry` |  |
| open | [src/header/map.rs:2724](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2724) | `size_hint` | overflow | `self.len - self.idx` |  |
| open | [src/header/map.rs:2775](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2775) | `or_insert` | unwrap/expect | `self.or_try_insert(default) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:2856](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2856) | `or_insert_with` | unwrap/expect | `self.or_try_insert_with(default) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:2979](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L2979) | `insert` | unwrap/expect | `self.try_insert(value).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:3005](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L3005) | `try_insert` | index | `[index]` |  |
| open | [src/header/map.rs:3027](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L3027) | `insert_entry` | unwrap/expect | `self.try_insert_entry(value) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:3186](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L3186) | `next_back` | index | `[self.index]` |  |
| open | [src/header/map.rs:3189](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L3189) | `next_back` | index | `self.map.extra_values()[idx]` |  |
| open | [src/header/map.rs:3388](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L3388) | `key` | index | `[self.index]` |  |
| open | [src/header/map.rs:3415](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L3415) | `get` | index | `[self.index]` |  |
| open | [src/header/map.rs:3439](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L3439) | `get_mut` | index | `[self.index]` |  |
| open | [src/header/map.rs:3466](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L3466) | `into_mut` | index | `[self.index]` |  |
| open | [src/header/map.rs:3542](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L3542) | `append` | index | `[idx]` |  |
| open | [src/header/map.rs:3594](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L3594) | `remove_entry` | index | `[self.index]` |  |
| open | [src/header/map.rs:3609](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/map.rs#L3609) | `remove_entry_mult` | index | `[self.index]` |  |
| open | [src/header/name.rs:43](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/name.rs#L43) | `?` | explicit panic | `PartialEq` |  |
| open | [src/header/name.rs:1084](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/name.rs#L1084) | `parse_hdr` | index | `table[*index as usize]` |  |
| open | [src/header/name.rs:1099](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/name.rs#L1099) | `parse_hdr` | index | `table[b as usize]` |  |
| open | [src/header/name.rs:1138](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/name.rs#L1138) | `from_bytes` | index | `HEADER_CHARS[*b as usize]` |  |
| open | [src/header/name.rs:1190](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/name.rs#L1190) | `from_lowercase` | index | `HEADER_CHARS_H2[b as usize]` |  |
| open | [src/header/name.rs:1253](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/name.rs#L1253) | `from_static` | index | `HEADER_CHARS_H2[name_bytes[i] as usize]` |  |
| open | [src/header/name.rs:1260](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/name.rs#L1260) | `from_static` | explicit panic | `panic!("HeaderName::from_static with invalid bytes")` |  |
| open | [src/header/name.rs:1528](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/name.rs#L1528) | `from_static` | unwrap/expect | `parse_hdr(hdr.as_bytes(), &mut buf, &HEADER_CHARS).expect("static str is invalid` |  |
| open | [src/header/name.rs:1556](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/name.rs#L1556) | `from` | index | `HEADER_CHARS[*b as usize]` |  |
| open | [src/header/name.rs:1614](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/name.rs#L1614) | `hash` | index | `HEADER_CHARS[b as usize]` |  |
| open | [src/header/name.rs:1630](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/name.rs#L1630) | `eq_ignore_ascii_case` | index | `HEADER_CHARS[*b as usize]` |  |
| open | [src/header/value.rs:66](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/value.rs#L66) | `from_static` | explicit panic | `panic!("HeaderValue::from_static with invalid bytes")` |  |
| open | [src/header/value.rs:167](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/value.rs#L167) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/header/value.rs:167](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/value.rs#L167) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/header/value.rs:197](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/value.rs#L197) | `from_maybe_shared_unchecked` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/header/value.rs:197](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/header/value.rs#L197) | `from_maybe_shared_unchecked` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/method.rs:357](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/method.rs#L357) | `as_str` | index | `[..*len as usize]` |  |
| open | [src/method.rs:429](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/method.rs#L429) | `write_checked` | index | `METHOD_CHARS[b as usize]` |  |
| open | [src/method.rs:435](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/method.rs#L435) | `write_checked` | index | `dst[i]` |  |
| open | [src/status.rs:135](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/status.rs#L135) | `as_str` | overflow | `(self.0.get() - 100)` |  |
| open | [src/uri/authority.rs:66](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/authority.rs#L66) | `from_static` | explicit panic | `panic!("static str is not valid authority")` |  |
| open | [src/uri/authority.rs:78](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/authority.rs#L78) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/authority.rs:78](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/authority.rs#L78) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/authority.rs:429](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/authority.rs#L429) | `host` | unwrap/expect | `auth .rsplit('@') .next() .expect("split always has at least 1 item");` |  |
| open | [src/uri/authority.rs:434](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/authority.rs#L434) | `host` | index | `host_port.as_bytes()[0]` |  |
| open | [src/uri/authority.rs:435](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/authority.rs#L435) | `host` | unwrap/expect | `host_port .find(']') .expect("parsing should validate brackets");` |  |
| open | [src/uri/authority.rs:441](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/authority.rs#L441) | `host` | unwrap/expect | `host_port .split(':') .next() .expect("split always has at least 1 item")` |  |
| open | [src/uri/authority.rs:514](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/authority.rs#L514) | `validate_authority_bytes` | index | `AUTHORITY_MAP[b as usize]` |  |
| open | [src/uri/mod.rs:285](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/mod.rs#L285) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/mod.rs:285](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/mod.rs#L285) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/mod.rs:304](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/mod.rs#L304) | `from_shared` | index | `s[0]` |  |
| open | [src/uri/mod.rs:332](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/mod.rs#L332) | `from_shared` | index | `s[0]` |  |
| open | [src/uri/mod.rs:365](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/mod.rs#L365) | `from_static` | explicit panic | `panic!("static str is not valid URI: {}", e)` |  |
| open | [src/uri/mod.rs:963](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/mod.rs#L963) | `eq` | index | `[..path.len()]` |  |
| open | [src/uri/mod.rs:970](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/mod.rs#L970) | `eq` | index | `[path.len()..]` |  |
| open | [src/uri/mod.rs:988](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/mod.rs#L988) | `eq` | index | `[..query.len()]` |  |
| open | [src/uri/mod.rs:992](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/mod.rs#L992) | `eq` | index | `[query.len()..]` |  |
| open | [src/uri/path.rs:71](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/path.rs#L71) | `from_static` | explicit panic | `panic!("static str is not valid path")` |  |
| open | [src/uri/path.rs:83](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/path.rs#L83) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/path.rs:83](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/path.rs#L83) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/path.rs:280](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/path.rs#L280) | `fmt` | index | `self.data.as_bytes()[0]` |  |
| open | [src/uri/path.rs:495](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/path.rs#L495) | `scan_path_and_query` | index | `PATH_MAP[bytes[i] as usize]` |  |
| open | [src/uri/path.rs:518](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/path.rs#L518) | `scan_path_and_query` | index | `QUERY_MAP[bytes[i] as usize]` |  |
| open | [src/uri/scheme.rs:65](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/scheme.rs#L65) | `as_str` | explicit panic | `unreachable!()` |  |
| open | [src/uri/scheme.rs:136](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/scheme.rs#L136) | `eq` | explicit panic | `unreachable!()` |  |
| open | [src/uri/scheme.rs:249](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/scheme.rs#L249) | `parse_exact` | index | `SCHEME_CHARS[b as usize]` |  |
| open | [src/uri/scheme.rs:286](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/uri/scheme.rs#L286) | `parse` | index | `SCHEME_CHARS[b as usize]` |  |
| open | [src/version.rs:72](https://github.com/ninehusky/http/blob/6e1c020e9f7ed5c40f6adf47d5dcc6bc67be56b6/src/version.rs#L72) | `fmt` | explicit panic | `unreachable!()` |  |
