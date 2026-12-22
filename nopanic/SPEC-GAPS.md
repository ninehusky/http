# Std/alloc calls Flux cannot show are panic-free (http 1.6.0, run http16-a2)

Regenerate: tally of 'call to X may panic' errors in the run's stdout.log. Count = call sites in http.

```
154 distinct std callees, 578 call sites
35 NoMIRAvailable core::fmt::{impl#12}::write_str
22 UnresolvedCall alloc::vec::{impl#16}::index_mut
22 Transitive core::cmp::impls::{impl#9}::eq
21 UnresolvedCall alloc::vec::{impl#15}::index
18 NoMIRAvailable bytes::bytes::{impl#0}::copy_from_slice
16 NoMIRAvailable core::fmt::builders::{impl#4}::field
14 UnresolvedCall core::result::{impl#28}::from_residual
13 NoMIRAvailable core::intrinsics::discriminant_value
12 Transitive core::result::{impl#0}::map_err
10 NotInCallGraph core::convert::TryInto::try_into
10 NoMIRAvailable core::fmt::{impl#12}::debug_tuple_field1_finish
9 NoMIRAvailable core::fmt::{impl#12}::debug_struct
9 NoMIRAvailable core::fmt::builders::{impl#4}::finish
9 Transitive core::convert::{impl#3}::into
9 NotInCallGraph core::convert::AsRef::as_ref
9 Transitive core::str::{impl#0}::eq_ignore_ascii_case
9 NoMIRAvailable core::fmt::{impl#12}::debug_struct_field1_finish
8 NotInCallGraph core::convert::Into::into
8 NoMIRAvailable core::panicking::panic_fmt
8 NoMIRAvailable bytes::bytes::{impl#6}::deref
8 NotInCallGraph core::clone::Clone::clone
8 NoMIRAvailable itoa::{impl#3}::new
8 NoMIRAvailable itoa::{impl#3}::format
7 NotInCallGraph core::ops::function::FnOnce::call_once
7 Transitive core::iter::traits::iterator::Iterator::partial_cmp
6 Transitive core::slice::cmp::{impl#3}::partial_cmp
6 Transitive core::str::traits::{impl#3}::partial_cmp
6 Transitive core::slice::ascii::{impl#0}::eq_ignore_ascii_case
6 Transitive core::cmp::impls::{impl#9}::ne
5 Transitive alloc::boxed::{impl#9}::new
```
