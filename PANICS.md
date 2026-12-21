# Panic ledger

http 0.2.12: 117 open (1 crashed fns; 1 failing preconditions; 574 other errors; run http02-r5, finished)

Generated from /home/user/http/PANICS.tsv on 2026-12-21. Statuses and the method are described in ledger.py.

## Awaiting sign-off

None.

## Functions Flux crashed on (unchecked)

- `http::header::map::{impl#1}::rebuild` at [src/header/map.rs:1645](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1645): Flux panicked at `crates/flux-refineck/src/type_env.rs:610:18`

## All sites

Links are pinned to commit c980be6c69.

| status | site | fn | kind | code | note |
|---|---|---|---|---|---|
| open | [src/extensions.rs:16](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/extensions.rs#L16) | `write` | explicit panic | `unreachable!("TypeId calls write_u64")` |  |
| open | [src/header/map.rs:301](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L301) | `?` | explicit panic | `PartialEq` |  |
| open | [src/header/map.rs:449](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L449) | `new` | unwrap/expect | `HeaderMap::try_with_capacity(0).unwrap()` |  |
| open | [src/header/map.rs:477](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L477) | `with_capacity` | unwrap/expect | `Self::try_with_capacity(capacity).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:522](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L522) | `try_with_capacity` | overflow | `(raw_cap - 1)` |  |
| open | [src/header/map.rs:674](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L674) | `reserve` | unwrap/expect | `self.try_reserve(additional) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:719](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L719) | `try_reserve` | overflow | `self.mask = cap as Size - 1` |  |
| open | [src/header/map.rs:764](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L764) | `get2` | index | `[found]` |  |
| open | [src/header/map.rs:794](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L794) | `get_mut` | index | `[found]` |  |
| open | [src/header/map.rs:1053](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1053) | `value_iter` | index | `[idx]` |  |
| open | [src/header/map.rs:1078](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1078) | `value_iter_mut` | index | `[idx]` |  |
| open | [src/header/map.rs:1124](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1124) | `entry` | unwrap/expect | `key.try_entry(self).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:1164](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1164) | `try_entry2` | index | `[$pos]` |  |
| open | [src/header/map.rs:1164](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1164) | `try_entry2` | index | `$map.indices[$probe]` |  |
| open | [src/header/map.rs:1228](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1228) | `insert` | unwrap/expect | `self.try_insert(key, val).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:1277](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1277) | `try_insert2` | index | `[$pos]` |  |
| open | [src/header/map.rs:1289](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1289) | `try_insert2` | index | `self.indices[probe]` |  |
| open | [src/header/map.rs:1305](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1305) | `insert_occupied` | index | `[index]` |  |
| open | [src/header/map.rs:1309](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1309) | `insert_occupied` | index | `[index]` |  |
| open | [src/header/map.rs:1318](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1318) | `insert_occupied_mult` | index | `[index]` |  |
| open | [src/header/map.rs:1373](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1373) | `append` | unwrap/expect | `self.try_append(key, value) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:1422](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1422) | `try_append2` | index | `[$pos]` |  |
| open | [src/header/map.rs:1434](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1434) | `try_append2` | index | `self.indices[probe]` |  |
| open | [src/header/map.rs:1439](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1439) | `try_append2` | index | `[pos]` |  |
| open | [src/header/map.rs:1471](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1471) | `find` | index | `[i]` |  |
| open | [src/header/map.rs:1532](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1532) | `remove` | index | `[idx]` |  |
| open | [src/header/map.rs:1554](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1554) | `remove_found` | index | `self.indices[probe]` |  |
| open | [src/header/map.rs:1575](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1575) | `remove_found` | index | `[links.next]` |  |
| open | [src/header/map.rs:1576](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1576) | `remove_found` | index | `[links.tail]` |  |
| open | [src/header/map.rs:1758](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1758) | `try_grow` | index | `[first_ideal..]` |  |
| open | [src/header/map.rs:1767](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1767) | `try_grow` | overflow | `self.capacity() - self.entries.len()` |  |
| open | [src/header/map.rs:1791](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1791) | `remove_extra_value` | index | `[idx]` |  |
| open | [src/header/map.rs:1806](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1806) | `remove_extra_value` | unwrap/expect | `raw_links[prev].as_mut().unwrap()` |  |
| open | [src/header/map.rs:1810](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1810) | `remove_extra_value` | index | `[next]` |  |
| open | [src/header/map.rs:1815](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1815) | `remove_extra_value` | unwrap/expect | `raw_links[next].as_mut().unwrap()` |  |
| open | [src/header/map.rs:1819](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1819) | `remove_extra_value` | index | `[prev]` |  |
| open | [src/header/map.rs:1825](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1825) | `remove_extra_value` | index | `[prev]` |  |
| open | [src/header/map.rs:1826](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1826) | `remove_extra_value` | index | `[next]` |  |
| open | [src/header/map.rs:1853](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1853) | `remove_extra_value` | index | `[idx]` |  |
| open | [src/header/map.rs:1866](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1866) | `remove_extra_value` | unwrap/expect | `raw_links[entry_idx].as_mut().unwrap()` |  |
| open | [src/header/map.rs:1871](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1871) | `remove_extra_value` | index | `[extra_idx]` |  |
| open | [src/header/map.rs:1879](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1879) | `remove_extra_value` | unwrap/expect | `raw_links[entry_idx].as_mut().unwrap()` |  |
| open | [src/header/map.rs:1884](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L1884) | `remove_extra_value` | index | `[extra_idx]` |  |
| open | [src/header/map.rs:2092](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2092) | `extend` | explicit panic | `panic!("expected a header name, but got None")` |  |
| open | [src/header/map.rs:2097](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2097) | `extend` | unwrap/expect | `self.try_entry2(key).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:2171](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2171) | `default` | unwrap/expect | `HeaderMap::try_with_capacity(0).expect("zero capacity should never fail")` |  |
| open | [src/header/map.rs:2230](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2230) | `append_value` | index | `[links.tail]` |  |
| open | [src/header/map.rs:2291](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2291) | `size_hint` | overflow | `map.entries.len() - self.entry` |  |
| open | [src/header/map.rs:2321](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2321) | `next_unsafe` | index | `[self.entry]` |  |
| open | [src/header/map.rs:2323](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2323) | `next_unsafe` | unwrap/expect | `self.cursor.unwrap()` |  |
| open | [src/header/map.rs:2329](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2329) | `next_unsafe` | index | `[idx]` |  |
| open | [src/header/map.rs:2354](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2354) | `size_hint` | overflow | `map.entries.len() - self.entry` |  |
| open | [src/header/map.rs:2465](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2465) | `size_hint` | overflow | `self.len - self.idx` |  |
| open | [src/header/map.rs:2516](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2516) | `or_insert` | unwrap/expect | `self.or_try_insert(default) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:2597](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2597) | `or_insert_with` | unwrap/expect | `self.or_try_insert_with(default) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:2720](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2720) | `insert` | unwrap/expect | `self.try_insert(value).expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:2746](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2746) | `try_insert` | index | `[index]` |  |
| open | [src/header/map.rs:2768](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2768) | `insert_entry` | unwrap/expect | `self.try_insert_entry(value) .expect("size overflows MAX_SIZE")` |  |
| open | [src/header/map.rs:2927](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2927) | `next_back` | index | `[self.index]` |  |
| open | [src/header/map.rs:2930](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L2930) | `next_back` | index | `[idx]` |  |
| open | [src/header/map.rs:3003](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L3003) | `next_back` | index | `[self.index]` |  |
| open | [src/header/map.rs:3012](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L3012) | `next_back` | index | `[idx]` |  |
| open | [src/header/map.rs:3104](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L3104) | `key` | index | `[self.index]` |  |
| open | [src/header/map.rs:3131](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L3131) | `get` | index | `[self.index]` |  |
| open | [src/header/map.rs:3155](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L3155) | `get_mut` | index | `[self.index]` |  |
| open | [src/header/map.rs:3182](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L3182) | `into_mut` | index | `[self.index]` |  |
| open | [src/header/map.rs:3257](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L3257) | `append` | index | `[idx]` |  |
| open | [src/header/map.rs:3306](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L3306) | `remove_entry` | index | `[self.index]` |  |
| open | [src/header/map.rs:3323](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L3323) | `remove_entry_mult` | index | `[self.index]` |  |
| open | [src/header/map.rs:3476](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L3476) | `index` | index | `(*self.0)[idx]` |  |
| open | [src/header/map.rs:3485](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L3485) | `index_mut` | index | `(*self.0)[idx]` |  |
| open | [src/header/map.rs:3600](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/map.rs#L3600) | `to_raw_capacity` | explicit panic | `panic!( "requested capacity {} too large: overflow while converting to raw capac` |  |
| open | [src/header/name.rs:43](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/name.rs#L43) | `?` | explicit panic | `PartialEq` |  |
| open | [src/header/name.rs:1079](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/name.rs#L1079) | `parse_hdr` | index | `table[*index as usize]` |  |
| open | [src/header/name.rs:1127](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/name.rs#L1127) | `from_bytes` | index | `HEADER_CHARS[*b as usize]` |  |
| open | [src/header/name.rs:1179](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/name.rs#L1179) | `from_lowercase` | index | `HEADER_CHARS_H2[b as usize]` |  |
| open | [src/header/name.rs:1264](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/name.rs#L1264) | `from_static` | index | `HEADER_CHARS_H2[name_bytes[i] as usize]` |  |
| open | [src/header/name.rs:1270](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/name.rs#L1270) | `from_static` | index | `([] as [u8; 0])[0]` |  |
| open | [src/header/name.rs:1540](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/name.rs#L1540) | `from_static` | unwrap/expect | `parse_hdr(hdr.as_bytes(), &mut buf, &HEADER_CHARS).expect("static str is invalid` |  |
| open | [src/header/name.rs:1568](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/name.rs#L1568) | `from` | index | `HEADER_CHARS[*b as usize]` |  |
| open | [src/header/name.rs:1626](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/name.rs#L1626) | `hash` | index | `HEADER_CHARS[b as usize]` |  |
| open | [src/header/name.rs:1640](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/name.rs#L1640) | `eq_ignore_ascii_case` | index | `HEADER_CHARS[*b as usize]` |  |
| open | [src/header/value.rs:88](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/value.rs#L88) | `from_static` | index | `([] as [u8; 0])[0]` |  |
| open | [src/header/value.rs:183](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/value.rs#L183) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/header/value.rs:183](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/value.rs#L183) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/header/value.rs:207](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/value.rs#L207) | `from_maybe_shared_unchecked` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/header/value.rs:207](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/header/value.rs#L207) | `from_maybe_shared_unchecked` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/method.rs:342](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/method.rs#L342) | `as_str` | index | `[..*len as usize]` |  |
| open | [src/method.rs:413](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/method.rs#L413) | `write_checked` | index | `METHOD_CHARS[b as usize]` |  |
| open | [src/method.rs:419](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/method.rs#L419) | `write_checked` | index | `dst[i]` |  |
| open | [src/status.rs:136](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/status.rs#L136) | `as_str` | overflow | `(self.0.get() - 100)` |  |
| open | [src/uri/authority.rs:49](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/authority.rs#L49) | `from_static` | unwrap/expect | `Authority::from_shared(Bytes::from_static(src.as_bytes())) .expect("static str i` |  |
| open | [src/uri/authority.rs:61](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/authority.rs#L61) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/authority.rs:61](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/authority.rs#L61) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/authority.rs:85](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/authority.rs#L85) | `parse` | index | `URI_CHARS[b as usize]` |  |
| open | [src/uri/authority.rs:488](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/authority.rs#L488) | `host` | unwrap/expect | `auth .rsplitn(2, '@') .next() .expect("split always has at least 1 item");` |  |
| open | [src/uri/authority.rs:493](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/authority.rs#L493) | `host` | index | `host_port.as_bytes()[0]` |  |
| open | [src/uri/authority.rs:494](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/authority.rs#L494) | `host` | unwrap/expect | `host_port .find(']') .expect("parsing should validate brackets");` |  |
| open | [src/uri/authority.rs:500](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/authority.rs#L500) | `host` | unwrap/expect | `host_port .split(':') .next() .expect("split always has at least 1 item")` |  |
| open | [src/uri/mod.rs:285](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/mod.rs#L285) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/mod.rs:285](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/mod.rs#L285) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/mod.rs:304](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/mod.rs#L304) | `from_shared` | index | `s[0]` |  |
| open | [src/uri/mod.rs:332](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/mod.rs#L332) | `from_shared` | index | `s[0]` |  |
| open | [src/uri/mod.rs:365](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/mod.rs#L365) | `from_static` | explicit panic | `panic!("static str is not valid URI: {}", e)` |  |
| open | [src/uri/mod.rs:957](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/mod.rs#L957) | `eq` | index | `[..path.len()]` |  |
| open | [src/uri/mod.rs:964](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/mod.rs#L964) | `eq` | index | `[path.len()..]` |  |
| open | [src/uri/mod.rs:982](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/mod.rs#L982) | `eq` | index | `[..query.len()]` |  |
| open | [src/uri/mod.rs:986](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/mod.rs#L986) | `eq` | index | `[query.len()..]` |  |
| open | [src/uri/path.rs:127](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/path.rs#L127) | `from_static` | unwrap/expect | `PathAndQuery::from_shared(src).unwrap()` |  |
| open | [src/uri/path.rs:138](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/path.rs#L138) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/path.rs:138](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/path.rs#L138) | `from_maybe_shared` | unwrap/expect | `(&mut slot as &mut dyn std::any::Any) .downcast_mut::<Option<$out_ty>>() .unwrap` |  |
| open | [src/uri/path.rs:335](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/path.rs#L335) | `fmt` | index | `self.data.as_bytes()[0]` |  |
| open | [src/uri/scheme.rs:65](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/scheme.rs#L65) | `as_str` | explicit panic | `unreachable!()` |  |
| open | [src/uri/scheme.rs:136](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/scheme.rs#L136) | `eq` | explicit panic | `unreachable!()` |  |
| open | [src/uri/scheme.rs:251](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/scheme.rs#L251) | `parse_exact` | index | `SCHEME_CHARS[b as usize]` |  |
| open | [src/uri/scheme.rs:288](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/uri/scheme.rs#L288) | `parse` | index | `SCHEME_CHARS[b as usize]` |  |
| open | [src/version.rs:72](https://github.com/ninehusky/http/blob/c980be6c6996e8772aba03b3ea9cb78c17bf677c/src/version.rs#L72) | `fmt` | explicit panic | `unreachable!()` |  |
