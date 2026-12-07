# Adversarial Audit of Retained High-Confidence Pairs — Part 1/2 (n=87)

## [1] reveal_clean_18_8821 | voutf (debian) | cat=off_by_one_boundary (CWE-193)
- **IDs**: `reveal:train:18` -> `reveal:train:8821` | **sim**: 0.9951 | **sig_changed**: False | **old_acc**: False (code_modified)
- **Summary**: Changes `len -= cut` to `len -= cut + 1` to match `ptr += cut + 1`, preventing cumulative off-by-one length under-decrement and heap over-read past the end of `print_buffer`.
```diff
--- reveal:train:18
+++ reveal:train:8821
@@ -17,11 +17,11 @@
  }
  if ( 0 == cut ) cut = width - 1 ;
  ( void ) fwrite ( ptr , cut + 1 , 1 , config -> errors ) ;
  fputs ( "\n" , config -> errors ) ;
  ptr += cut + 1 ;
- len -= cut ;
+ len -= cut + 1 ;
  }
  else {
  fputs ( ptr , config -> errors ) ;
  len = 0 ;
  }
```

## [2] reveal_clean_28_15745 | parse_arg (debian) | cat=infinite_loop_resource_exhaustion (CWE-835)
- **IDs**: `reveal:train:28` -> `reveal:train:15745` | **sim**: 0.9905 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Saves `saved_offset = offset` on entry and advances `offset` to `tvb_reported_length(tvb)` when `offset == saved_offset`, preventing an infinite loop in callers iterating over `parse_arg`.
```diff
--- reveal:train:28
+++ reveal:train:15745
@@ -1,8 +1,9 @@
 static gint parse_arg ( tvbuff_t * tvb , packet_info * pinfo , proto_item * header_item , guint encoding , gint offset , proto_tree * field_tree , gboolean is_reply_to , guint8 type_id , guint8 field_code , guint8 * * signature , guint8 * signature_length , gint field_starting_offset ) {
  gint length ;
  gint padding_start ;
+ gint saved_offset = offset ;
  const gchar * header_type_name = NULL ;
  switch ( type_id ) {
  case ARG_INVALID : header_type_name = "invalid" ;
  offset = round_to_8byte ( offset + 1 , field_starting_offset ) ;
  break ;
@@ -260,7 +261,11 @@
  proto_item_append_text ( header_item , "%s" , header_type_name ) ;
  }
  if ( offset > ( gint ) tvb_reported_length ( tvb ) ) {
  offset = ( gint ) tvb_reported_length ( tvb ) ;
  }
+ else if ( offset == saved_offset ) {
+ proto_tree_add_expert ( field_tree , pinfo , & ei_alljoyn_empty_arg , tvb , offset , 0 ) ;
+ offset = ( gint ) tvb_reported_length ( tvb ) ;
+ }
  return offset ;
  }
```

## [3] reveal_clean_121_17823 | psf_fwrite (debian) | cat=input_or_type_validation (CWE-20)
- **IDs**: `reveal:train:121` -> `reveal:train:17823` | **sim**: 0.9636 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Adds `if (bytes == 0 || items == 0) return 0;` at the start of `psf_fwrite` before `psf->vio.write(...) / bytes` and `total / bytes`, preventing integer division by zero.
```diff
--- reveal:train:121
+++ reveal:train:17823
@@ -1,8 +1,9 @@
 sf_count_t psf_fwrite ( const void * ptr , sf_count_t bytes , sf_count_t items , SF_PRIVATE * psf ) {
  sf_count_t total = 0 ;
  ssize_t count ;
+ if ( bytes == 0 || items == 0 ) return 0 ;
  if ( psf -> virtual_io ) return psf -> vio . write ( ptr , bytes * items , psf -> vio_user_data ) / bytes ;
  items *= bytes ;
  if ( items <= 0 ) return 0 ;
  while ( items > 0 ) {
  count = ( items > SENSIBLE_SIZE ) ? SENSIBLE_SIZE : items ;
```

## [4] reveal_clean_347_2886 | handle_raw_login (debian) | cat=auth_access_or_path_validation (CWE-862)
- **IDs**: `reveal:train:347` -> `reveal:train:2886` | **sim**: 0.9607 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Adds `if (!users[userid].authenticated) return;` before accepting raw login packets and sets `users[userid].authenticated_raw = 1`, preventing unauthenticated users from switching to `CONN_RAW_UDP`.
```diff
--- reveal:train:347
+++ reveal:train:2886
@@ -1,10 +1,11 @@
 static void handle_raw_login ( char * packet , int len , struct query * q , int fd , int userid ) {
  char myhash [ 16 ] ;
  if ( len < 16 ) return ;
  if ( userid < 0 || userid >= created_users ) return ;
  if ( ! users [ userid ] . active || users [ userid ] . disabled ) return ;
+ if ( ! users [ userid ] . authenticated ) return ;
  if ( users [ userid ] . last_pkt + 60 < time ( NULL ) ) return ;
  if ( debug >= 1 ) {
  fprintf ( stderr , "IN login raw, len %d, from user %d\n" , len , userid ) ;
  }
  login_calculate ( myhash , 16 , password , users [ userid ] . seed + 1 ) ;
@@ -15,7 +16,8 @@
  tempin = ( struct sockaddr_in * ) & ( q -> from ) ;
  memcpy ( & ( users [ userid ] . host ) , & ( tempin -> sin_addr ) , sizeof ( struct in_addr ) ) ;
  user_set_conn_type ( userid , CONN_RAW_UDP ) ;
  login_calculate ( myhash , 16 , password , users [ userid ] . seed - 1 ) ;
  send_raw ( fd , myhash , 16 , userid , RAW_HDR_CMD_LOGIN , q ) ;
+ users [ userid ] . authenticated_raw = 1 ;
  }
  }
```

## [5] reveal_clean_401_1098 | get_variable_range (debian) | cat=auth_access_or_path_validation (CWE-862)
- **IDs**: `reveal:train:401` -> `reveal:train:1098` | **sim**: 0.9713 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Adds `if (!statistic_proc_security_check(vardata, (opfuncoid = get_opcode(sortop)))) return false;` before invoking the sort operator via `FunctionCall2Coll` on `pg_statistic` values, preventing unauthorized statistic data disclosure.
```diff
--- reveal:train:401
+++ reveal:train:1098
@@ -2,17 +2,19 @@
  Datum tmin = 0 ;
  Datum tmax = 0 ;
  bool have_data = false ;
  int16 typLen ;
  bool typByVal ;
+ Oid opfuncoid ;
  Datum * values ;
  int nvalues ;
  int i ;
  # ifdef NOT_USED if ( get_actual_variable_range ( root , vardata , sortop , min , max ) ) return true ;
  # endif if ( ! HeapTupleIsValid ( vardata -> statsTuple ) ) {
  return false ;
  }
+ if ( ! statistic_proc_security_check ( vardata , ( opfuncoid = get_opcode ( sortop ) ) ) ) return false ;
  get_typlenbyval ( vardata -> atttype , & typLen , & typByVal ) ;
  if ( get_attstatsslot ( vardata -> statsTuple , vardata -> atttype , vardata -> atttypmod , STATISTIC_KIND_HISTOGRAM , sortop , NULL , & values , & nvalues , NULL , NULL ) ) {
  if ( nvalues > 0 ) {
  tmin = datumCopy ( values [ 0 ] , typByVal , typLen ) ;
  tmax = datumCopy ( values [ nvalues - 1 ] , typByVal , typLen ) ;
@@ -26,11 +28,11 @@
  }
  if ( get_attstatsslot ( vardata -> statsTuple , vardata -> atttype , vardata -> atttypmod , STATISTIC_KIND_MCV , InvalidOid , NULL , & values , & nvalues , NULL , NULL ) ) {
  bool tmin_is_mcv = false ;
  bool tmax_is_mcv = false ;
  FmgrInfo opproc ;
- fmgr_info ( get_opcode ( sortop ) , & opproc ) ;
+ fmgr_info ( opfuncoid , & opproc ) ;
  for ( i = 0 ;
  i < nvalues ;
  i ++ ) {
  if ( ! have_data ) {
  tmin = tmax = values [ i ] ;
```

## [6] reveal_clean_485_396 | parse_content_disposition (debian) | cat=memory_resource_leak (CWE-401)
- **IDs**: `reveal:train:485` -> `reveal:train:396` | **sim**: 0.9634 | **sig_changed**: False | **old_acc**: False (call_added)
- **Summary**: Calls `rfc822_parser_deinit(&parser)` both on early error return when `rfc822_parse_mime_token` fails and before function exit, fixing resource leaks from `rfc822_parser_init`.
```diff
--- reveal:train:485
+++ reveal:train:396
@@ -5,11 +5,14 @@
  * filename_r = NULL ;
  if ( content_disposition == NULL ) return ;
  rfc822_parser_init ( & parser , ( const unsigned char * ) content_disposition , strlen ( content_disposition ) , NULL ) ;
  rfc822_skip_lwsp ( & parser ) ;
  str = t_str_new ( 32 ) ;
- if ( rfc822_parse_mime_token ( & parser , str ) < 0 ) return ;
+ if ( rfc822_parse_mime_token ( & parser , str ) < 0 ) {
+ rfc822_parser_deinit ( & parser ) ;
+ return ;
+ }
  rfc2231_parse ( & parser , & results ) ;
  filename2 = NULL ;
  for ( ;
  * results != NULL ;
  results += 2 ) {
@@ -20,6 +23,7 @@
  if ( strcasecmp ( results [ 0 ] , "filename*" ) == 0 ) filename2 = results [ 1 ] ;
  }
  if ( * filename_r == NULL ) {
  * filename_r = filename2 ;
  }
+ rfc822_parser_deinit ( & parser ) ;
  }
```

## [7] reveal_clean_575_672 | uwsgi_php_request (debian) | cat=auth_access_or_path_validation (CWE-22)
- **IDs**: `reveal:train:575` -> `reveal:train:672` | **sim**: 0.9849 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Adds an `else if (uphp.docroot)` branch checking `uwsgi_starts_with(real_filename, ..., uphp.docroot, ...)` and returning 403 on mismatch, preventing directory traversal outside the default docroot when `allowed_docroot` is unset.
```diff
--- reveal:train:575
+++ reveal:train:672
@@ -117,10 +117,18 @@
  }
  usl = usl -> next ;
  }
  uwsgi_403 ( wsgi_req ) ;
  uwsgi_log ( "PHP security error: %s is not under an allowed docroot\n" , real_filename ) ;
+ return - 1 ;
+ }
+ else if ( uphp . docroot ) {
+ if ( ! uwsgi_starts_with ( real_filename , real_filename_len , uphp . docroot , uphp . docroot_len ) ) {
+ goto secure ;
+ }
+ uwsgi_403 ( wsgi_req ) ;
+ uwsgi_log ( "PHP security error: %s is not under the default docroot\n" , real_filename ) ;
  return - 1 ;
  }
  secure : if ( stat ( real_filename , & php_stat ) ) {
  uwsgi_404 ( wsgi_req ) ;
  return UWSGI_OK ;
```

## [8] reveal_clean_654_10917 | cine_read_header (debian) | cat=infinite_loop_resource_exhaustion (CWE-400)
- **IDs**: `reveal:train:654` -> `reveal:train:10917` | **sim**: 0.9947 | **sig_changed**: False | **old_acc**: True (error_check)
- **Summary**: Adds `if (avio_feof(pb)) return AVERROR_INVALIDDATA;` inside the `i < st->duration` index-entry loop, preventing unbounded CPU and memory exhaustion from a crafted large `st->duration`.
```diff
--- reveal:train:654
+++ reveal:train:10917
@@ -138,8 +138,11 @@
  set_metadata_int ( & st -> metadata , "crop_right" , avio_rl32 ( pb ) , 1 ) ;
  set_metadata_int ( & st -> metadata , "crop_bottom" , avio_rl32 ( pb ) , 1 ) ;
  avio_seek ( pb , offImageOffsets , SEEK_SET ) ;
  for ( i = 0 ;
  i < st -> duration ;
- i ++ ) av_add_index_entry ( st , avio_rl64 ( pb ) , i , 0 , 0 , AVINDEX_KEYFRAME ) ;
+ i ++ ) {
+ if ( avio_feof ( pb ) ) return AVERROR_INVALIDDATA ;
+ av_add_index_entry ( st , avio_rl64 ( pb ) , i , 0 , 0 , AVINDEX_KEYFRAME ) ;
+ }
  return 0 ;
  }
```

## [9] reveal_clean_738_5903 | m_authenticate (debian) | cat=input_or_type_validation (CWE-20)
- **IDs**: `reveal:train:738` -> `reveal:train:5903` | **sim**: 0.9603 | **sig_changed**: False | **old_acc**: True (condition_added)
- **Summary**: Rejects `parv[1]` starting with `:` or containing `' '` with `exit_client` before interpolating `parv[1]` into `ENCAP ... SASL ... S %s`/`C %s`, preventing IRC parameter injection and SASL `EXTERNAL` certfp spoofing.
```diff
--- reveal:train:738
+++ reveal:train:5903
@@ -2,10 +2,14 @@
  struct Client * agent_p = NULL ;
  struct Client * saslserv_p = NULL ;
  if ( ! IsCapable ( source_p , CLICAP_SASL ) ) return 0 ;
  if ( strlen ( client_p -> id ) == 3 ) {
  exit_client ( client_p , client_p , client_p , "Mixing client and server protocol" ) ;
+ return 0 ;
+ }
+ if ( * parv [ 1 ] == ':' || strchr ( parv [ 1 ] , ' ' ) ) {
+ exit_client ( client_p , client_p , client_p , "Malformed AUTHENTICATE" ) ;
  return 0 ;
  }
  saslserv_p = find_named_client ( ConfigFileEntry . sasl_service ) ;
  if ( saslserv_p == NULL || ! IsService ( saslserv_p ) ) {
  sendto_one ( source_p , form_str ( ERR_SASLABORTED ) , me . name , EmptyString ( source_p -> name ) ? "*" : source_p -> name ) ;
```

## [10] reveal_clean_751_17730 | xsltEvalStaticAttrValueTemplate (chrome) | cat=input_or_type_validation (CWE-843)
- **IDs**: `reveal:train:751` -> `reveal:train:17730` | **sim**: 0.9737 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Adds `inst->type != XML_ELEMENT_NODE` validation before passing `inst` to `xsltGetNsProp`, preventing type confusion when non-element XML nodes are supplied.
```diff
--- reveal:train:751
+++ reveal:train:17730
@@ -1,9 +1,9 @@
 const xmlChar * xsltEvalStaticAttrValueTemplate ( xsltStylesheetPtr style , xmlNodePtr inst , const xmlChar * name , const xmlChar * ns , int * found ) {
  const xmlChar * ret ;
  xmlChar * expr ;
- if ( ( style == NULL ) || ( inst == NULL ) || ( name == NULL ) ) return ( NULL ) ;
+ if ( ( style == NULL ) || ( inst == NULL ) || ( name == NULL ) || ( inst -> type != XML_ELEMENT_NODE ) ) return ( NULL ) ;
  expr = xsltGetNsProp ( inst , name , ns ) ;
  if ( expr == NULL ) {
  * found = 0 ;
  return ( NULL ) ;
  }
```

## [11] reveal_clean_1104_13592 | iax2_add_ts_fields (debian) | cat=infinite_loop_resource_exhaustion (CWE-835)
- **IDs**: `reveal:train:1104` -> `reveal:train:13592` | **sim**: 0.9184 | **sig_changed**: True | **old_acc**: True (bounds_check)
- **Summary**: Guards the timestamp rollover `while (abs_secs < pinfo->fd->abs_ts.secs - 16)` loop with `if (pinfo->abs_ts.secs - abs_secs > MAX_SECS_DIFF)`, preventing an infinite/excessive loop when `guint32 longts` wraps or packet timestamps differ greatly.
```diff
--- reveal:train:1104
+++ reveal:train:13592
@@ -1,31 +1,36 @@
-static void iax2_add_ts_fields ( packet_info * pinfo , proto_tree * iax2_tree , iax_packet_data * iax_packet , guint16 shortts ) {
- guint32 longts = shortts ;
+static void iax2_add_ts_fields ( packet_info * pinfo , proto_tree * iax2_tree , tvbuff_t * tvb , iax_packet_data * iax_packet , guint16 shortts ) {
+ guint longts = shortts ;
  nstime_t ts ;
  proto_item * item ;
  if ( iax_packet -> call_data == NULL ) {
  return ;
  }
  if ( iax_packet -> abstime . secs == - 1 ) {
  time_t start_secs = iax_packet -> call_data -> start_time . secs ;
  time_t abs_secs = start_secs + longts / 1000 ;
+ if ( pinfo -> abs_ts . secs - abs_secs > MAX_SECS_DIFF ) {
+ proto_tree_add_expert ( iax2_tree , pinfo , & ei_iax_invalid_ts , tvb , 0 , 0 ) ;
+ }
+ else {
  while ( abs_secs < pinfo -> fd -> abs_ts . secs - 16 ) {
  longts += 32768 ;
  abs_secs = start_secs + longts / 1000 ;
+ }
  }
  iax_packet -> abstime . secs = abs_secs ;
  iax_packet -> abstime . nsecs = iax_packet -> call_data -> start_time . nsecs + ( longts % 1000 ) * 1000000 ;
  if ( iax_packet -> abstime . nsecs >= 1000000000 ) {
  iax_packet -> abstime . nsecs -= 1000000000 ;
  iax_packet -> abstime . secs ++ ;
  }
  }
  iax2_info -> timestamp = longts ;
  if ( iax2_tree ) {
- item = proto_tree_add_time ( iax2_tree , hf_iax2_absts , NULL , 0 , 0 , & iax_packet -> abstime ) ;
+ item = proto_tree_add_time ( iax2_tree , hf_iax2_absts , tvb , 0 , 0 , & iax_packet -> abstime ) ;
  PROTO_ITEM_SET_GENERATED ( item ) ;
  ts = pinfo -> fd -> abs_ts ;
  nstime_delta ( & ts , & ts , & iax_packet -> abstime ) ;
- item = proto_tree_add_time ( iax2_tree , hf_iax2_lateness , NULL , 0 , 0 , & ts ) ;
+ item = proto_tree_add_time ( iax2_tree , hf_iax2_lateness , tvb , 0 , 0 , & ts ) ;
  PROTO_ITEM_SET_GENERATED ( item ) ;
  }
  }
```

## [12] reveal_clean_1304_8955 | xsltAttrListTemplateProcess (chrome) | cat=input_or_type_validation (CWE-843)
- **IDs**: `reveal:train:1304` -> `reveal:train:8955` | **sim**: 0.9957 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Adds `target->type != XML_ELEMENT_NODE` validation before dereferencing `target->properties`, preventing type confusion on non-element XML nodes.
```diff
--- reveal:train:1304
+++ reveal:train:8955
@@ -2,11 +2,11 @@
  xmlAttrPtr attr , copy , last ;
  xmlNodePtr oldInsert , text ;
  xmlNsPtr origNs = NULL , copyNs = NULL ;
  const xmlChar * value ;
  xmlChar * valueAVT ;
- if ( ( ctxt == NULL ) || ( target == NULL ) || ( attrs == NULL ) ) return ( NULL ) ;
+ if ( ( ctxt == NULL ) || ( target == NULL ) || ( attrs == NULL ) || ( target -> type != XML_ELEMENT_NODE ) ) return ( NULL ) ;
  oldInsert = ctxt -> insert ;
  ctxt -> insert = target ;
  if ( target -> properties ) {
  last = target -> properties ;
  while ( last -> next != NULL ) last = last -> next ;
```

## [13] reveal_clean_1506_9564 | dissect_pbb_tlvblock (debian) | cat=integer_overflow_signedness (CWE-190)
- **IDs**: `reveal:train:1506` -> `reveal:train:9564` | **sim**: 0.9955 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Widens `c = indexEnd - indexStart + 1` from `guint8` to `guint` and guards the loop with `if (c > 0)`, preventing 8-bit integer wraparound to 0 and division by zero in `length / c`.
```diff
--- reveal:train:1506
+++ reveal:train:9564
@@ -125,20 +125,22 @@
  if ( ( tlvFlags & TLV_HAS_MULTIVALUE ) == 0 ) {
  offset += length ;
  }
  else {
  int i ;
- guint8 c = indexEnd - indexStart + 1 ;
+ guint c = indexEnd - indexStart + 1 ;
+ if ( c > 0 ) {
  tlvValue_tree = proto_item_add_subtree ( tlvValue_item , ett_packetbb_tlv_value ) ;
  for ( i = indexStart ;
  i <= indexEnd ;
  i ++ ) {
  proto_tree_add_item ( tlvValue_tree , hf_packetbb_tlv_multivalue , tvb , offset , length / c , ENC_NA ) ;
  offset += ( length / c ) ;
  }
  }
  }
+ }
  tlvCount ++ ;
  }
  proto_item_append_text ( tlvBlock_item , " (%d TLVs)" , tlvCount ) ;
  return offset ;
  }
```

## [14] reveal_clean_1704_9982 | mszipd_init (debian) | cat=integer_overflow_signedness (CWE-195)
- **IDs**: `reveal:train:1704` -> `reveal:train:9982` | **sim**: 0.9932 | **sig_changed**: False | **old_acc**: False (code_modified)
- **Summary**: Replaces `if (!input_buffer_size)` with `if (input_buffer_size < 2)` after rounding, preventing negative signed values from passing the check and wrapping when cast to `(size_t)input_buffer_size` in `system->alloc`.
```diff
--- reveal:train:1704
+++ reveal:train:9982
@@ -1,10 +1,10 @@
 struct mszipd_stream * mszipd_init ( struct mspack_system * system , struct mspack_file * input , struct mspack_file * output , int input_buffer_size , int repair_mode ) {
  struct mszipd_stream * zip ;
  if ( ! system ) return NULL ;
  input_buffer_size = ( input_buffer_size + 1 ) & - 2 ;
- if ( ! input_buffer_size ) return NULL ;
+ if ( input_buffer_size < 2 ) return NULL ;
  if ( ! ( zip = ( struct mszipd_stream * ) system -> alloc ( system , sizeof ( struct mszipd_stream ) ) ) ) {
  return NULL ;
  }
  zip -> inbuf = ( unsigned char * ) system -> alloc ( system , ( size_t ) input_buffer_size ) ;
  if ( ! zip -> inbuf ) {
```

## [15] reveal_clean_1845_7684 | pdf_load_xobject (debian) | cat=input_or_type_validation (CWE-843)
- **IDs**: `reveal:train:1845` -> `reveal:train:7684` | **sim**: 0.9132 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Adds `if (!pdf_is_stream(ctx, dict)) fz_throw(...)` at the entry of `pdf_load_xobject`, preventing non-stream or NULL PDF objects from being loaded and cached as XObjects.
```diff
--- reveal:train:1845
+++ reveal:train:7684
@@ -1,7 +1,8 @@
 pdf_xobject * pdf_load_xobject ( fz_context * ctx , pdf_document * doc , pdf_obj * dict ) {
  pdf_xobject * form ;
+ if ( ! pdf_is_stream ( ctx , dict ) ) fz_throw ( ctx , FZ_ERROR_SYNTAX , "XObject must be a stream" ) ;
  if ( ( form = pdf_find_item ( ctx , pdf_drop_xobject_imp , dict ) ) != NULL ) return form ;
  form = fz_malloc_struct ( ctx , pdf_xobject ) ;
  FZ_INIT_STORABLE ( form , 1 , pdf_drop_xobject_imp ) ;
  form -> obj = NULL ;
  form -> iteration = 0 ;
```

## [16] reveal_clean_2153_4680 | ossl_asn1_decode0 (debian) | cat=bounds_check (CWE-125)
- **IDs**: `reveal:train:2153` -> `reveal:train:4680` | **sim**: 0.9977 | **sig_changed**: False | **old_acc**: False (code_modified)
- **Summary**: Passes `length - hlen` instead of `length` to `int_ossl_asn1_decode0_cons` after advancing `*pp += hlen`, preventing an out-of-bounds read past the ASN.1 input buffer.
```diff
--- reveal:train:2153
+++ reveal:train:4680
@@ -28,11 +28,11 @@
  rb_yield ( arg ) ;
  }
  if ( j & V_ASN1_CONSTRUCTED ) {
  * pp += hlen ;
  off += hlen ;
- asn1data = int_ossl_asn1_decode0_cons ( pp , length , len , & off , depth , yield , j , tag , tag_class , & inner_read ) ;
+ asn1data = int_ossl_asn1_decode0_cons ( pp , length - hlen , len , & off , depth , yield , j , tag , tag_class , & inner_read ) ;
  inner_read += hlen ;
  }
  else {
  if ( ( j & 0x01 ) && ( len == 0 ) ) ossl_raise ( eASN1Error , "Infinite length for primitive value" ) ;
  asn1data = int_ossl_asn1_decode0_prim ( pp , len , hlen , tag , tag_class , & inner_read ) ;
```

## [17] reveal_clean_2175_5650 | do_uncompress (debian) | cat=infinite_loop_resource_exhaustion (CWE-835)
- **IDs**: `reveal:train:2175` -> `reveal:train:5650` | **sim**: 0.9727 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Caps `zfx->algo1hack < 4`, increments `algo1hack`, and sets `leave = 1` to break out of the `do ... while` inflate loop, preventing an infinite loop DoS when decompressing crafted `algo == 1` inputs.
```diff
--- reveal:train:2175
+++ reveal:train:5650
@@ -1,8 +1,9 @@
 static int do_uncompress ( compress_filter_context_t * zfx , z_stream * zs , IOBUF a , size_t * ret_len ) {
  int zrc ;
  int rc = 0 ;
+ int leave = 0 ;
  size_t n ;
  int nread , count ;
  int refill = ! zs -> avail_in ;
  if ( DBG_FILTER ) log_debug ( "begin inflate: avail_in=%u, avail_out=%u, inbuf=%u\n" , ( unsigned ) zs -> avail_in , ( unsigned ) zs -> avail_out , ( unsigned ) zfx -> inbufsize ) ;
  do {
@@ -12,14 +13,15 @@
  # else zs -> next_in = ( Bytef * ) zfx -> inbuf ;
  # endif count = zfx -> inbufsize - n ;
  nread = iobuf_read ( a , zfx -> inbuf + n , count ) ;
  if ( nread == - 1 ) nread = 0 ;
  n += nread ;
- if ( nread < count && zfx -> algo == 1 ) {
+ if ( nread < count && zfx -> algo == 1 && zfx -> algo1hack < 4 ) {
  * ( zfx -> inbuf + n ) = 0xFF ;
- zfx -> algo1hack = 1 ;
+ zfx -> algo1hack ++ ;
  n ++ ;
+ leave = 1 ;
  }
  zs -> avail_in = n ;
  }
  refill = 1 ;
  if ( DBG_FILTER ) log_debug ( "enter inflate: avail_in=%u, avail_out=%u\n" , ( unsigned ) zs -> avail_in , ( unsigned ) zs -> avail_out ) ;
@@ -30,10 +32,10 @@
  else if ( zrc != Z_OK && zrc != Z_BUF_ERROR ) {
  if ( zs -> msg ) log_fatal ( "zlib inflate problem: %s\n" , zs -> msg ) ;
  else log_fatal ( "zlib inflate problem: rc=%d\n" , zrc ) ;
  }
  }
- while ( zs -> avail_out && zrc != Z_STREAM_END && zrc != Z_BUF_ERROR ) ;
+ while ( zs -> avail_out && zrc != Z_STREAM_END && zrc != Z_BUF_ERROR && ! leave ) ;
  * ret_len = zfx -> outbufsize - zs -> avail_out ;
  if ( DBG_FILTER ) log_debug ( "do_uncompress: returning %u bytes\n" , ( unsigned ) * ret_len ) ;
  return rc ;
  }
```

## [18] reveal_clean_2228_14653 | kq_init (chrome) | cat=uninitialized_memory (CWE-457)
- **IDs**: `reveal:train:2228` -> `reveal:train:14653` | **sim**: 0.9704 | **sig_changed**: False | **old_acc**: True (zero_init)
- **Summary**: Zero-initializes `kqueueop->changes[0]` via `memset` after `malloc` before passing it to the `kevent()` syscall, preventing uninitialized `struct kevent` fields (`fflags`, `data`, `udata`) from being read.
```diff
--- reveal:train:2228
+++ reveal:train:14653
@@ -25,10 +25,11 @@
  for ( i = 0 ;
  i < NSIG ;
  ++ i ) {
  TAILQ_INIT ( & kqueueop -> evsigevents [ i ] ) ;
  }
+ memset ( & kqueueop -> changes [ 0 ] , 0 , sizeof kqueueop -> changes [ 0 ] ) ;
  kqueueop -> changes [ 0 ] . ident = - 1 ;
  kqueueop -> changes [ 0 ] . filter = EVFILT_READ ;
  kqueueop -> changes [ 0 ] . flags = EV_ADD ;
  if ( kevent ( kq , kqueueop -> changes , 1 , kqueueop -> events , NEVENT , NULL ) != 1 || kqueueop -> events [ 0 ] . ident != - 1 || kqueueop -> events [ 0 ] . flags != EV_ERROR ) {
  event_warn ( "%s: detected broken kqueue;
```

## [19] reveal_clean_2349_10395 | mode (debian) | cat=integer_overflow_signedness (CWE-190)
- **IDs**: `reveal:train:2349` -> `reveal:train:10395` | **sim**: 0.9971 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Validates `len >= EVP_GCM_TLS_EXPLICIT_IV_LEN`/`EVP_CCM_TLS_EXPLICIT_IV_LEN` and `len >= EVP_GCM_TLS_TAG_LEN`/`cctx->M` before subtracting in `EVP_CTRL_AEAD_TLS1_AAD`, preventing unsigned integer underflow.
```diff
--- reveal:train:2349
+++ reveal:train:10395
@@ -202,12 +202,16 @@
  case EVP_CTRL_AEAD_TLS1_AAD : if ( arg != EVP_AEAD_TLS1_AAD_LEN ) return 0 ;
  memcpy ( EVP_CIPHER_CTX_buf_noconst ( c ) , ptr , arg ) ;
  gctx -> tls_aad_len = arg ;
  {
  unsigned int len = EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] << 8 | EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] ;
+ if ( len < EVP_GCM_TLS_EXPLICIT_IV_LEN ) return 0 ;
  len -= EVP_GCM_TLS_EXPLICIT_IV_LEN ;
- if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) len -= EVP_GCM_TLS_TAG_LEN ;
+ if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) {
+ if ( len < EVP_GCM_TLS_TAG_LEN ) return 0 ;
+ len -= EVP_GCM_TLS_TAG_LEN ;
+ }
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] = len >> 8 ;
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] = len & 0xff ;
  }
  return EVP_GCM_TLS_TAG_LEN ;
  case EVP_CTRL_COPY : {
@@ -507,12 +511,16 @@
  case EVP_CTRL_AEAD_TLS1_AAD : if ( arg != EVP_AEAD_TLS1_AAD_LEN ) return 0 ;
  memcpy ( EVP_CIPHER_CTX_buf_noconst ( c ) , ptr , arg ) ;
  cctx -> tls_aad_len = arg ;
  {
  uint16_t len = EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] << 8 | EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] ;
+ if ( len < EVP_CCM_TLS_EXPLICIT_IV_LEN ) return 0 ;
  len -= EVP_CCM_TLS_EXPLICIT_IV_LEN ;
- if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) len -= cctx -> M ;
+ if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) {
+ if ( len < cctx -> M ) return 0 ;
+ len -= cctx -> M ;
+ }
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] = len >> 8 ;
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] = len & 0xff ;
  }
  return cctx -> M ;
  case EVP_CTRL_CCM_SET_IV_FIXED : if ( arg != EVP_CCM_TLS_FIXED_IV_LEN ) return 0 ;
```

## [20] reveal_clean_2373_16961 | event_base_priority_init (chrome) | cat=memory_resource_leak (CWE-401)
- **IDs**: `reveal:train:2373` -> `reveal:train:16961` | **sim**: 0.9666 | **sig_changed**: False | **old_acc**: True (condition_added)
- **Summary**: Returns early when `npriorities == base->nactivequeues` and always frees `base->activequeues` when non-zero before reallocating, fixing a memory leak when `npriorities == base->nactivequeues` previously skipped `free` and overwrote the pointer.
```diff
--- reveal:train:2373
+++ reveal:train:16961
@@ -1,9 +1,10 @@
 int event_base_priority_init ( struct event_base * base , int npriorities ) {
  int i ;
  if ( base -> event_count_active ) return ( - 1 ) ;
- if ( base -> nactivequeues && npriorities != base -> nactivequeues ) {
+ if ( npriorities == base -> nactivequeues ) return ( 0 ) ;
+ if ( base -> nactivequeues ) {
  for ( i = 0 ;
  i < base -> nactivequeues ;
  ++ i ) {
  free ( base -> activequeues [ i ] ) ;
  }
```

## [21] reveal_clean_2711_3662 | handle_raw_ping (debian) | cat=auth_access_or_path_validation (CWE-22/285/862)
- **IDs**: `reveal:train:2711` -> `reveal:train:3662` | **sim**: 0.932 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Replaces check_user_and_ip with check_authenticated_user_and_ip and adds an explicit users[userid].authenticated_raw check to block unauthenticated raw ping packets.
```diff
--- reveal:train:2711
+++ reveal:train:3662
@@ -1,9 +1,10 @@
 static void handle_raw_ping ( struct query * q , int dns_fd , int userid ) {
- if ( check_user_and_ip ( userid , q ) != 0 ) {
+ if ( check_authenticated_user_and_ip ( userid , q ) != 0 ) {
  return ;
  }
+ if ( ! users [ userid ] . authenticated_raw ) return ;
  users [ userid ] . last_pkt = time ( NULL ) ;
  memcpy ( & ( users [ userid ] . q ) , q , sizeof ( struct query ) ) ;
  if ( debug >= 1 ) {
  fprintf ( stderr , "IN ping raw, from user %d\n" , userid ) ;
  }
```

## [22] reveal_clean_2726_3546 | asf_write_packet (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:2726` -> `reveal:train:3546` | **sim**: 0.9271 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Validates pts against [-PREROLL_TIME, (INT_MAX-3)/10000LL*ASF_INDEXED_INTERVAL-PREROLL_TIME] before scaling by 10000 and casting start_sec to int.
```diff
--- reveal:train:2726
+++ reveal:train:3546
@@ -12,10 +12,14 @@
  codec = s -> streams [ pkt -> stream_index ] -> codec ;
  stream = & asf -> streams [ pkt -> stream_index ] ;
  if ( codec -> codec_type == AVMEDIA_TYPE_AUDIO ) flags &= ~ AV_PKT_FLAG_KEY ;
  pts = ( pkt -> pts != AV_NOPTS_VALUE ) ? pkt -> pts : pkt -> dts ;
  av_assert0 ( pts != AV_NOPTS_VALUE ) ;
+ if ( pts < - PREROLL_TIME || pts > ( INT_MAX - 3 ) / 10000LL * ASF_INDEXED_INTERVAL - PREROLL_TIME ) {
+ av_log ( s , AV_LOG_ERROR , "input pts %" PRId64 " is invalid\n" , pts ) ;
+ return AVERROR ( EINVAL ) ;
+ }
  pts *= 10000 ;
  asf -> duration = FFMAX ( asf -> duration , pts + pkt -> duration * 10000 ) ;
  packet_number = asf -> nb_packets ;
  put_frame ( s , stream , s -> streams [ pkt -> stream_index ] , pkt -> dts , pkt -> data , pkt -> size , flags ) ;
  start_sec = ( int ) ( ( PREROLL_TIME * 10000 + pts + ASF_INDEXED_INTERVAL - 1 ) / ASF_INDEXED_INTERVAL ) ;
```

## [23] reveal_clean_2777_6862 | metakey_h (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:2777` -> `reveal:train:6862` | **sim**: 0.9691 | **sig_changed**: False | **old_acc**: False (argument_changed)
- **Summary**: Rejects cipher == 0 and digest == 0 in METAKEY negotiation by returning false instead of setting c->incipher = NULL and c->indigest = NULL.
```diff
--- reveal:train:2777
+++ reveal:train:6862
@@ -43,11 +43,12 @@
  }
  c -> inbudget = byte_budget ( c -> incipher ) ;
  c -> status . decryptin = true ;
  }
  else {
- c -> incipher = NULL ;
+ logger ( LOG_ERR , "%s (%s) uses null cipher!" , c -> name , c -> hostname ) ;
+ return false ;
  }
  c -> inmaclength = maclength ;
  if ( digest ) {
  c -> indigest = EVP_get_digestbynid ( digest ) ;
  if ( ! c -> indigest ) {
@@ -58,11 +59,12 @@
  logger ( LOG_ERR , "%s (%s) uses bogus MAC length!" , c -> name , c -> hostname ) ;
  return false ;
  }
  }
  else {
- c -> indigest = NULL ;
+ logger ( LOG_ERR , "%s (%s) uses null digest!" , c -> name , c -> hostname ) ;
+ return false ;
  }
  c -> incompression = compression ;
  c -> allow_request = CHALLENGE ;
  return send_challenge ( c ) ;
  }
```

## [24] reveal_clean_2906_17052 | parseSCUSCPRole (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:2906` -> `reveal:train:17052` | **sim**: 0.9147 | **sig_changed**: False | **old_acc**: True (size_clamped)
- **Summary**: Replaces unbounded memcpy(role->SOPClassUID, buf, UIDLength) and role->SOPClassUID[UIDLength] = '\0' with size-bounded OFStandard::strlcpy using sizeof(role->SOPClassUID).
```diff
--- reveal:train:2906
+++ reveal:train:17052
@@ -8,12 +8,14 @@
  EXTRACT_SHORT_BIG ( buf , UIDLength ) ;
  buf += 2 ;
  if ( availData - 4 < role -> length ) return makeLengthError ( "SCU-SCP role list" , availData , 0 , role -> length ) ;
  if ( role -> length < 4 ) return makeLengthError ( "SCU-SCP role list UID" , role -> length , 4 ) ;
  if ( role -> length - 4 < UIDLength ) return makeLengthError ( "SCU-SCP role list UID" , role -> length , 0 , UIDLength ) ;
- ( void ) memcpy ( role -> SOPClassUID , buf , UIDLength ) ;
- role -> SOPClassUID [ UIDLength ] = '\0' ;
+ OFStandard : : strlcpy ( role -> SOPClassUID , ( char * ) buf , sizeof ( role -> SOPClassUID ) ) ;
+ if ( UIDLength > sizeof ( role -> SOPClassUID ) ) {
+ DCMNET_WARN ( "Provided role SOP Class UID " << role -> SOPClassUID << " is shorter than its announced length " << UIDLength << " (ignored)" ) ;
+ }
  buf += UIDLength ;
  role -> SCURole = * buf ++ ;
  role -> SCPRole = * buf ++ ;
  * length = 2 + 2 + role -> length ;
  DCMNET_TRACE ( "Subitem parse: Type " << STD_NAMESPACE hex << STD_NAMESPACE setfill ( '0' ) << STD_NAMESPACE setw ( 2 ) << ( unsigned int ) role -> type << STD_NAMESPACE dec << ", Length " << STD_NAMESPACE setw ( 4 ) << ( int ) role -> length << ", Content: " << role -> SOPClassUID << " " << ( int ) role -> SCURole << " " << ( int ) role -> SCPRole ) ;
```

## [25] reveal_clean_3042_8083 | copy_backptr (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:3042` -> `reveal:train:8083` | **sim**: 0.9216 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Adds an early check for cnt <= 0 in copy_backptr so non-positive counts cannot bypass the output-end check, rewind c->out backwards, or corrupt av_memcpy_backptr.
```diff
--- reveal:train:3042
+++ reveal:train:8083
@@ -1,7 +1,11 @@
 static inline void copy_backptr ( LZOContext * c , int back , int cnt ) {
  register uint8_t * dst = c -> out ;
+ if ( cnt <= 0 ) {
+ c -> error |= AV_LZO_ERROR ;
+ return ;
+ }
  if ( dst - c -> out_start < back ) {
  c -> error |= AV_LZO_INVALID_BACKPTR ;
  return ;
  }
  if ( cnt > c -> out_end - dst ) {
```

## [26] reveal_clean_3099_1771 | DecodeAsn1DerOctetString (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:3099` -> `reveal:train:1771` | **sim**: 0.9672 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Rejects length == UINT32_MAX before SCMalloc(length + 1) and memcpy(..., length) to prevent uint32_t wraparound to a 0-byte allocation and heap overflow.
```diff
--- reveal:train:3099
+++ reveal:train:1771
@@ -14,11 +14,14 @@
  d_ptr ++ ;
  if ( DecodeAsn1BuildValue ( & d_ptr , & length , numbytes , errcode ) == - 1 ) {
  return NULL ;
  }
  }
- if ( length > max_size ) return NULL ;
+ if ( length == UINT32_MAX || length > max_size ) {
+ if ( errcode ) * errcode = ERR_DER_ELEMENT_SIZE_TOO_BIG ;
+ return NULL ;
+ }
  a = Asn1GenericNew ( ) ;
  if ( a == NULL ) return NULL ;
  a -> type = ASN1_OCTETSTRING ;
  a -> strlen = length ;
  a -> str = SCMalloc ( length + 1 ) ;
```

## [27] reveal_clean_3149_2670 | _zip_cdir_new (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:3149` -> `reveal:train:2670` | **sim**: 0.922 | **sig_changed**: False | **old_acc**: True (cast_added)
- **Summary**: Adds an overflow and negative-value guard (nentry > ((size_t)-1) / sizeof(*(cd->entry))) before multiplying and allocating cd->entry with malloc.
```diff
--- reveal:train:3149
+++ reveal:train:2670
@@ -2,11 +2,11 @@
  struct zip_cdir * cd ;
  if ( ( cd = ( struct zip_cdir * ) malloc ( sizeof ( * cd ) ) ) == NULL ) {
  _zip_error_set ( error , ZIP_ER_MEMORY , 0 ) ;
  return NULL ;
  }
- if ( ( cd -> entry = ( struct zip_dirent * ) malloc ( sizeof ( * ( cd -> entry ) ) * nentry ) ) == NULL ) {
+ if ( nentry > ( ( size_t ) - 1 ) / sizeof ( * ( cd -> entry ) ) || ( cd -> entry = ( struct zip_dirent * ) malloc ( sizeof ( * ( cd -> entry ) ) * ( size_t ) nentry ) ) == NULL ) {
  _zip_error_set ( error , ZIP_ER_MEMORY , 0 ) ;
  free ( cd ) ;
  return NULL ;
  }
  cd -> nentry = nentry ;
```

## [28] reveal_clean_3274_11744 | http_parser_parse_req (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:3274` -> `reveal:train:11744` | **sim**: 0.9883 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Calls validate_hdr_content_length(heap, hh) after mime_parser_parse in both fast and slow HTTP request parsing paths to reject invalid/smuggled Content-Length headers.
```diff
--- reveal:train:3274
+++ reveal:train:11744
@@ -64,10 +64,13 @@
  return PARSE_RESULT_ERROR ;
  }
  ParseResult ret = mime_parser_parse ( & parser -> m_mime_parser , heap , hh -> m_fields_impl , start , end , must_copy_strings , eof ) ;
  if ( ret == PARSE_RESULT_DONE ) {
  ret = validate_hdr_host ( hh ) ;
+ }
+ if ( ret == PARSE_RESULT_DONE ) {
+ ret = validate_hdr_content_length ( heap , hh ) ;
  }
  return ret ;
  }
  # endif slow_case : method_start = nullptr ;
  method_end = nullptr ;
@@ -185,9 +188,12 @@
  parser -> m_parsing_http = false ;
  ParseResult ret = mime_parser_parse ( & parser -> m_mime_parser , heap , hh -> m_fields_impl , start , end , must_copy_strings , eof ) ;
  if ( ret == PARSE_RESULT_DONE ) {
  ret = validate_hdr_host ( hh ) ;
  }
+ if ( ret == PARSE_RESULT_DONE ) {
+ ret = validate_hdr_content_length ( heap , hh ) ;
+ }
  return ret ;
  }
  return mime_parser_parse ( & parser -> m_mime_parser , heap , hh -> m_fields_impl , start , end , must_copy_strings , eof ) ;
  }
```

## [29] reveal_clean_3402_14052 | dwarf_elf_object_access_load_section (debian) | cat=null_pointer_dereference (CWE-476)
- **IDs**: `reveal:train:3402` -> `reveal:train:14052` | **sim**: 0.9333 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Checks if data->d_buf is NULL after elf_getdata and returns DW_DLV_ERROR instead of returning DW_DLV_OK with a NULL *section_data pointer.
```diff
--- reveal:train:3402
+++ reveal:train:14052
@@ -14,9 +14,13 @@
  data = elf_getdata ( scn , NULL ) ;
  if ( data == NULL ) {
  * error = DW_DLE_MDE ;
  return DW_DLV_ERROR ;
  }
+ if ( ! data -> d_buf ) {
+ * error = DW_DLE_MDE ;
+ return DW_DLV_ERROR ;
+ }
  * section_data = data -> d_buf ;
  }
  return DW_DLV_OK ;
  }
```

## [30] reveal_clean_3496_13072 | rlvl_destroy (debian) | cat=use_after_free_double_free (CWE-416/415)
- **IDs**: `reveal:train:3496` -> `reveal:train:13072` | **sim**: 0.9545 | **sig_changed**: False | **old_acc**: False (statement_added)
- **Summary**: Sets rlvl->bands = NULL immediately after jas_free(rlvl->bands) inside the if (rlvl->bands) guard, preventing double-free on repeated rlvl_destroy calls.
```diff
--- reveal:train:3496
+++ reveal:train:13072
@@ -6,7 +6,8 @@
  bandno < rlvl -> numbands ;
  ++ bandno , ++ band ) {
  band_destroy ( band ) ;
  }
  jas_free ( rlvl -> bands ) ;
+ rlvl -> bands = NULL ;
  }
  }
```

## [31] reveal_clean_3539_5223 | main (debian) | cat=auth_access_or_path_validation (CWE-22/285/862)
- **IDs**: `reveal:train:3539` -> `reveal:train:5223` | **sim**: 0.9953 | **sig_changed**: False | **old_acc**: False (statement_added)
- **Summary**: Enables ARCHIVE_EXTRACT_SECURE_NOABSOLUTEPATHS by default in cpio->extract_flags (only disabling it under OPTION_INSECURE) to prevent arbitrary absolute-path file overwrites.
```diff
--- reveal:train:3539
+++ reveal:train:5223
@@ -27,10 +27,11 @@
  cpio -> compress = '\0' ;
  cpio -> extract_flags = ARCHIVE_EXTRACT_NO_AUTODIR ;
  cpio -> extract_flags |= ARCHIVE_EXTRACT_NO_OVERWRITE_NEWER ;
  cpio -> extract_flags |= ARCHIVE_EXTRACT_SECURE_SYMLINKS ;
  cpio -> extract_flags |= ARCHIVE_EXTRACT_SECURE_NODOTDOT ;
+ cpio -> extract_flags |= ARCHIVE_EXTRACT_SECURE_NOABSOLUTEPATHS ;
  cpio -> extract_flags |= ARCHIVE_EXTRACT_PERM ;
  cpio -> extract_flags |= ARCHIVE_EXTRACT_FFLAGS ;
  cpio -> extract_flags |= ARCHIVE_EXTRACT_ACL ;
  # if ! defined ( _WIN32 ) && ! defined ( __CYGWIN__ ) if ( geteuid ( ) == 0 ) cpio -> extract_flags |= ARCHIVE_EXTRACT_OWNER ;
  # endif cpio -> bytes_per_block = 512 ;
@@ -77,10 +78,11 @@
  break ;
  case 'j' : cpio -> compress = opt ;
  break ;
  case OPTION_INSECURE : cpio -> extract_flags &= ~ ARCHIVE_EXTRACT_SECURE_SYMLINKS ;
  cpio -> extract_flags &= ~ ARCHIVE_EXTRACT_SECURE_NODOTDOT ;
+ cpio -> extract_flags &= ~ ARCHIVE_EXTRACT_SECURE_NOABSOLUTEPATHS ;
  break ;
  case 'L' : cpio -> option_follow_links = 1 ;
  break ;
  case 'l' : cpio -> option_link = 1 ;
  break ;
```

## [32] reveal_clean_3604_14952 | ieee80211_radiotap_iterator_init (debian) | cat=uninitialized_memory (CWE-457/908)
- **IDs**: `reveal:train:3604` -> `reveal:train:14952` | **sim**: 0.989 | **sig_changed**: False | **old_acc**: False (statement_added)
- **Summary**: Initializes iterator->_next_ns_data = NULL in ieee80211_radiotap_iterator_init, preventing an uninitialized pointer in caller-allocated iterator structs.
```diff
--- reveal:train:3604
+++ reveal:train:14952
@@ -6,10 +6,11 @@
  iterator -> _max_length = get_unaligned_le16 ( & radiotap_header -> it_len ) ;
  iterator -> _arg_index = 0 ;
  iterator -> _bitmap_shifter = get_unaligned_le32 ( & radiotap_header -> it_present ) ;
  iterator -> _arg = ( guint8 * ) radiotap_header + sizeof ( * radiotap_header ) ;
  iterator -> _reset_on_ext = 0 ;
+ iterator -> _next_ns_data = NULL ;
  iterator -> _next_bitmap = & radiotap_header -> it_present ;
  iterator -> _next_bitmap ++ ;
  iterator -> _vns = vns ;
  iterator -> current_namespace = & radiotap_ns ;
  iterator -> is_radiotap_ns = 1 ;
```

## [33] reveal_clean_3625_4371 | xsltEvalTemplateString (chrome) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:3625` -> `reveal:train:4371` | **sim**: 0.9762 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Checks inst->type != XML_ELEMENT_NODE before accessing inst->children in xsltEvalTemplateString, preventing type confusion on non-element XML nodes.
```diff
--- reveal:train:3625
+++ reveal:train:4371
@@ -1,9 +1,9 @@
 xmlChar * xsltEvalTemplateString ( xsltTransformContextPtr ctxt , xmlNodePtr contextNode , xmlNodePtr inst ) {
  xmlNodePtr oldInsert , insert = NULL ;
  xmlChar * ret ;
- if ( ( ctxt == NULL ) || ( contextNode == NULL ) || ( inst == NULL ) ) return ( NULL ) ;
+ if ( ( ctxt == NULL ) || ( contextNode == NULL ) || ( inst == NULL ) || ( inst -> type != XML_ELEMENT_NODE ) ) return ( NULL ) ;
  if ( inst -> children == NULL ) return ( NULL ) ;
  insert = xmlNewDocNode ( ctxt -> output , NULL , ( const xmlChar * ) "fake" , NULL ) ;
  if ( insert == NULL ) {
  xsltTransformError ( ctxt , NULL , contextNode , "Failed to create temporary node\n" ) ;
  return ( NULL ) ;
```

## [34] reveal_clean_3627_5568 | PSCharStringToSplines (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:3627` -> `reveal:train:5568` | **sim**: 0.9986 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Adds a check for len < 4 before reading 4 bytes from type1 and subtracting 4 from len, preventing an out-of-bounds buffer read.
```diff
--- reveal:train:3627
+++ reveal:train:5568
@@ -54,10 +54,15 @@
  else if ( v <= 254 ) {
  stack [ sp ++ ] = - ( v - 251 ) * 256 - * type1 ++ - 108 ;
  -- len ;
  }
  else {
+ if ( len < 4 ) {
+ LogError ( _ ( "Not enough data: %d < 4" ) , len ) ;
+ len = 0 ;
+ break ;
+ }
  int val = ( * type1 << 24 ) | ( type1 [ 1 ] << 16 ) | ( type1 [ 2 ] << 8 ) | type1 [ 3 ] ;
  stack [ sp ++ ] = val ;
  type1 += 4 ;
  len -= 4 ;
  if ( is_type2 ) {
```

## [35] reveal_clean_3751_10852 | PyString_DecodeEscape (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:3751` -> `reveal:train:10852` | **sim**: 0.9852 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Checks len > PY_SSIZE_T_MAX / 4 when recode_encoding is set before computing newlen = 4 * len and allocating the output string buffer.
```diff
--- reveal:train:3751
+++ reveal:train:10852
@@ -1,11 +1,16 @@
 PyObject * PyString_DecodeEscape ( const char * s , Py_ssize_t len , const char * errors , Py_ssize_t unicode , const char * recode_encoding ) {
  int c ;
  char * p , * buf ;
  const char * end ;
  PyObject * v ;
- Py_ssize_t newlen = recode_encoding ? 4 * len : len ;
+ Py_ssize_t newlen ;
+ if ( recode_encoding && ( len > PY_SSIZE_T_MAX / 4 ) ) {
+ PyErr_SetString ( PyExc_OverflowError , "string is too large" ) ;
+ return NULL ;
+ }
+ newlen = recode_encoding ? 4 * len : len ;
  v = PyString_FromStringAndSize ( ( char * ) NULL , newlen ) ;
  if ( v == NULL ) return NULL ;
  p = buf = PyString_AsString ( v ) ;
  end = s + len ;
  while ( s < end ) {
```

## [36] reveal_clean_3975_899 | rb_dlhandle_sym (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:3975` -> `reveal:train:899` | **sim**: 0.9976 | **sig_changed**: False | **old_acc**: False (call_target_changed)
- **Summary**: Replaces StringValuePtr(sym) with SafeStringValuePtr(sym) after rb_secure(2) so tainted strings cannot be passed to dlsym in restricted $SAFE modes.
```diff
--- reveal:train:3975
+++ reveal:train:899
@@ -7,11 +7,11 @@
  int i ;
  # if defined ( HAVE_DLERROR ) # define CHECK_DLERROR if ( err = dlerror ( ) ) {
  func = 0 ;
  }
  # else # define CHECK_DLERROR # endif rb_secure ( 2 ) ;
- name = StringValuePtr ( sym ) ;
+ name = SafeStringValuePtr ( sym ) ;
  Data_Get_Struct ( self , struct dl_handle , dlhandle ) ;
  if ( ! dlhandle -> open ) {
  rb_raise ( rb_eDLError , "closed handle" ) ;
  }
  handle = dlhandle -> ptr ;
```

## [37] reveal_clean_4145_11304 | eqjoinsel_inner (debian) | cat=auth_access_or_path_validation (CWE-22/285/862)
- **IDs**: `reveal:train:4145` -> `reveal:train:11304` | **sim**: 0.9792 | **sig_changed**: False | **old_acc**: True (condition_added)
- **Summary**: Guards get_attstatsslot with statistic_proc_security_check(vardata, opfuncoid) before passing MCV statistics to user-accessible equality operators, preventing restricted column data disclosure.
```diff
--- reveal:train:4145
+++ reveal:train:11304
@@ -2,10 +2,11 @@
  double selec ;
  double nd1 ;
  double nd2 ;
  bool isdefault1 ;
  bool isdefault2 ;
+ Oid opfuncoid ;
  Form_pg_statistic stats1 = NULL ;
  Form_pg_statistic stats2 = NULL ;
  bool have_mcvs1 = false ;
  Datum * values1 = NULL ;
  int nvalues1 = 0 ;
@@ -16,27 +17,28 @@
  int nvalues2 = 0 ;
  float4 * numbers2 = NULL ;
  int nnumbers2 = 0 ;
  nd1 = get_variable_numdistinct ( vardata1 , & isdefault1 ) ;
  nd2 = get_variable_numdistinct ( vardata2 , & isdefault2 ) ;
+ opfuncoid = get_opcode ( operator ) ;
  if ( HeapTupleIsValid ( vardata1 -> statsTuple ) ) {
  stats1 = ( Form_pg_statistic ) GETSTRUCT ( vardata1 -> statsTuple ) ;
- have_mcvs1 = get_attstatsslot ( vardata1 -> statsTuple , vardata1 -> atttype , vardata1 -> atttypmod , STATISTIC_KIND_MCV , InvalidOid , NULL , & values1 , & nvalues1 , & numbers1 , & nnumbers1 ) ;
+ if ( statistic_proc_security_check ( vardata1 , opfuncoid ) ) have_mcvs1 = get_attstatsslot ( vardata1 -> statsTuple , vardata1 -> atttype , vardata1 -> atttypmod , STATISTIC_KIND_MCV , InvalidOid , NULL , & values1 , & nvalues1 , & numbers1 , & nnumbers1 ) ;
  }
  if ( HeapTupleIsValid ( vardata2 -> statsTuple ) ) {
  stats2 = ( Form_pg_statistic ) GETSTRUCT ( vardata2 -> statsTuple ) ;
- have_mcvs2 = get_attstatsslot ( vardata2 -> statsTuple , vardata2 -> atttype , vardata2 -> atttypmod , STATISTIC_KIND_MCV , InvalidOid , NULL , & values2 , & nvalues2 , & numbers2 , & nnumbers2 ) ;
+ if ( statistic_proc_security_check ( vardata2 , opfuncoid ) ) have_mcvs2 = get_attstatsslot ( vardata2 -> statsTuple , vardata2 -> atttype , vardata2 -> atttypmod , STATISTIC_KIND_MCV , InvalidOid , NULL , & values2 , & nvalues2 , & numbers2 , & nnumbers2 ) ;
  }
  if ( have_mcvs1 && have_mcvs2 ) {
  FmgrInfo eqproc ;
  bool * hasmatch1 ;
  bool * hasmatch2 ;
  double nullfrac1 = stats1 -> stanullfrac ;
  double nullfrac2 = stats2 -> stanullfrac ;
  double matchprodfreq , matchfreq1 , matchfreq2 , unmatchfreq1 , unmatchfreq2 , otherfreq1 , otherfreq2 , totalsel1 , totalsel2 ;
  int i , nmatches ;
- fmgr_info ( get_opcode ( operator ) , & eqproc ) ;
+ fmgr_info ( opfuncoid , & eqproc ) ;
  hasmatch1 = ( bool * ) palloc0 ( nvalues1 * sizeof ( bool ) ) ;
  hasmatch2 = ( bool * ) palloc0 ( nvalues2 * sizeof ( bool ) ) ;
  matchprodfreq = 0.0 ;
  nmatches = 0 ;
  for ( i = 0 ;
```

## [38] reveal_clean_4237_11534 | mode (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:4237` -> `reveal:train:11534` | **sim**: 0.9983 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Checks len < EVP_GCM_TLS_EXPLICIT_IV_LEN and len < EVP_GCM_TLS_TAG_LEN before subtracting from unsigned int len in EVP_CTRL_AEAD_TLS1_AAD, preventing integer underflow.
```diff
--- reveal:train:4237
+++ reveal:train:11534
@@ -202,12 +202,16 @@
  case EVP_CTRL_AEAD_TLS1_AAD : if ( arg != EVP_AEAD_TLS1_AAD_LEN ) return 0 ;
  memcpy ( EVP_CIPHER_CTX_buf_noconst ( c ) , ptr , arg ) ;
  gctx -> tls_aad_len = arg ;
  {
  unsigned int len = EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] << 8 | EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] ;
+ if ( len < EVP_GCM_TLS_EXPLICIT_IV_LEN ) return 0 ;
  len -= EVP_GCM_TLS_EXPLICIT_IV_LEN ;
- if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) len -= EVP_GCM_TLS_TAG_LEN ;
+ if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) {
+ if ( len < EVP_GCM_TLS_TAG_LEN ) return 0 ;
+ len -= EVP_GCM_TLS_TAG_LEN ;
+ }
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] = len >> 8 ;
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] = len & 0xff ;
  }
  return EVP_GCM_TLS_TAG_LEN ;
  case EVP_CTRL_COPY : {
```

## [39] reveal_clean_4441_12521 | xmlrpc_char_encode (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:4441` -> `reveal:train:12521` | **sim**: 0.9786 | **sig_changed**: False | **old_acc**: False (statement_added)
- **Summary**: Replaces fixed-length memcpy(outbuffer, s->str, XMLRPC_BUFSIZE) (which over-reads past s->str) with NUL-termination via append_char(s, 0) and bounded strncpy.
```diff
--- reveal:train:4441
+++ reveal:train:12521
@@ -35,7 +35,8 @@
  }
  else {
  s -> append_char ( s , c ) ;
  }
  }
- memcpy ( outbuffer , s -> str , XMLRPC_BUFSIZE ) ;
+ s -> append_char ( s , 0 ) ;
+ strncpy ( outbuffer , s -> str , XMLRPC_BUFSIZE ) ;
  }
```

## [40] reveal_clean_4445_5659 | jbig2_decode_generic_mmr (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:4445` -> `reveal:train:5659` | **sim**: 0.9856 | **sig_changed**: False | **old_acc**: True (integer_type)
- **Summary**: Changes rowstride and y from signed int to uint32_t in jbig2_decode_generic_mmr, preventing negative rowstride sign-extension in memset(dst, 0, rowstride) and backward dst pointer arithmetic.
```diff
--- reveal:train:4445
+++ reveal:train:5659
@@ -1,11 +1,11 @@
 int jbig2_decode_generic_mmr ( Jbig2Ctx * ctx , Jbig2Segment * segment , const Jbig2GenericRegionParams * params , const byte * data , size_t size , Jbig2Image * image ) {
  Jbig2MmrCtx mmr ;
- const int rowstride = image -> stride ;
+ const uint32_t rowstride = image -> stride ;
  byte * dst = image -> data ;
  byte * ref = NULL ;
- int y ;
+ uint32_t y ;
  int code = 0 ;
  jbig2_decode_mmr_init ( & mmr , image -> width , image -> height , data , size ) ;
  for ( y = 0 ;
  y < image -> height ;
  y ++ ) {
```

## [41] reveal_clean_4655_8281 | activate_desktop_file (debian) | cat=auth_access_or_path_validation (CWE-22/285/862)
- **IDs**: `reveal:train:4655` -> `reveal:train:8281` | **sim**: 0.9267 | **sig_changed**: False | **old_acc**: False (call_removed)
- **Summary**: Removes the "_Launch Anyway" button for untrusted .desktop launchers in activate_desktop_file so users cannot execute untrusted desktop files without permission/trust checks.
```diff
--- reveal:train:4655
+++ reveal:train:8281
@@ -15,16 +15,15 @@
  primary = _ ( "Untrusted application launcher" ) ;
  display_name = nautilus_file_get_display_name ( file ) ;
  secondary = g_strdup_printf ( _ ( "The application launcher “%s” has not been marked as trusted. " "If you do not know the source of this file, launching it may be unsafe." ) , display_name ) ;
  dialog = gtk_message_dialog_new ( parameters -> parent_window , 0 , GTK_MESSAGE_WARNING , GTK_BUTTONS_NONE , NULL ) ;
  g_object_set ( dialog , "text" , primary , "secondary-text" , secondary , NULL ) ;
- gtk_dialog_add_button ( GTK_DIALOG ( dialog ) , _ ( "_Launch Anyway" ) , RESPONSE_RUN ) ;
- if ( nautilus_file_can_set_permissions ( file ) ) {
- gtk_dialog_add_button ( GTK_DIALOG ( dialog ) , _ ( "Mark as _Trusted" ) , RESPONSE_MARK_TRUSTED ) ;
- }
  gtk_dialog_add_button ( GTK_DIALOG ( dialog ) , _ ( "_Cancel" ) , GTK_RESPONSE_CANCEL ) ;
  gtk_dialog_set_default_response ( GTK_DIALOG ( dialog ) , GTK_RESPONSE_CANCEL ) ;
+ if ( nautilus_file_can_set_permissions ( file ) ) {
+ gtk_dialog_add_button ( GTK_DIALOG ( dialog ) , _ ( "Trust and _Launch" ) , GTK_RESPONSE_OK ) ;
+ }
  g_signal_connect ( dialog , "response" , G_CALLBACK ( untrusted_launcher_response_callback ) , parameters_desktop ) ;
  gtk_widget_show ( dialog ) ;
  g_free ( display_name ) ;
  g_free ( secondary ) ;
  return ;
```

## [42] reveal_clean_4825_3872 | compress_bidder_init (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:4825` -> `reveal:train:3872` | **sim**: 0.9497 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Rejects (code & 0x1f) > 16 with ARCHIVE_FATAL before setting state->maxcode_bits and shifting (1 << state->maxcode_bits), preventing oversized bit-widths and undefined shift overflow.
```diff
--- reveal:train:4825
+++ reveal:train:3872
@@ -20,10 +20,14 @@
  self -> skip = NULL ;
  self -> close = compress_filter_close ;
  ( void ) getbits ( self , 8 ) ;
  ( void ) getbits ( self , 8 ) ;
  code = getbits ( self , 8 ) ;
+ if ( ( code & 0x1f ) > 16 ) {
+ archive_set_error ( & self -> archive -> archive , - 1 , "Invalid compressed data" ) ;
+ return ( ARCHIVE_FATAL ) ;
+ }
  state -> maxcode_bits = code & 0x1f ;
  state -> maxcode = ( 1 << state -> maxcode_bits ) ;
  state -> use_reset_code = code & 0x80 ;
  state -> free_ent = 256 ;
  state -> stackp = state -> stack ;
```

## [43] reveal_clean_4827_4814 | ztype (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:4827` -> `reveal:train:4814` | **sim**: 0.9347 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Checks r_has_type(&op[-1], t_struct) || r_has_type(&op[-1], t_astruct) before reading op[-1].value.pstruct in ztype, preventing type confusion and invalid pointer dereference.
```diff
--- reveal:train:4827
+++ reveal:train:4814
@@ -4,11 +4,11 @@
  int code = array_get ( imemory , op , ( long ) r_btype ( op - 1 ) , & tnref ) ;
  if ( code < 0 ) return code ;
  if ( ! r_has_type ( & tnref , t_name ) ) {
  check_op ( 2 ) ;
  {
- if ( op [ - 1 ] . value . pstruct != 0x00 ) {
+ if ( ( r_has_type ( & op [ - 1 ] , t_struct ) || r_has_type ( & op [ - 1 ] , t_astruct ) ) && op [ - 1 ] . value . pstruct != 0x00 ) {
  const char * sname = gs_struct_type_name_string ( gs_object_type ( imemory , op [ - 1 ] . value . pstruct ) ) ;
  int code = name_ref ( imemory , ( const byte * ) sname , strlen ( sname ) , ( ref * ) ( op - 1 ) , 0 ) ;
  if ( code < 0 ) return code ;
  }
  else return_error ( gs_error_stackunderflow ) ;
```

## [44] reveal_clean_4956_9995 | http_RecvPostMessage (debian) | cat=auth_access_or_path_validation (CWE-22/285/862)
- **IDs**: `reveal:train:4956` -> `reveal:train:9995` | **sim**: 0.9913 | **sig_changed**: False | **old_acc**: False (statement_added)
- **Summary**: Guards fopen(filename, "wb") on non-virtual HTTP POST targets behind #ifdef UPNP_ENABLE_POST_WRITE and returns HTTP_NOT_FOUND by default to prevent unauthorized arbitrary file writes.
```diff
--- reveal:train:4956
+++ reveal:train:9995
@@ -11,13 +11,14 @@
  if ( Instr && Instr -> IsVirtualFile ) {
  Fp = ( virtualDirCallback . open ) ( filename , UPNP_WRITE ) ;
  if ( Fp == NULL ) return HTTP_INTERNAL_SERVER_ERROR ;
  }
  else {
- Fp = fopen ( filename , "wb" ) ;
+ # ifdef UPNP_ENABLE_POST_WRITE Fp = fopen ( filename , "wb" ) ;
  if ( Fp == NULL ) return HTTP_UNAUTHORIZED ;
- }
+ # else return HTTP_NOT_FOUND ;
+ # endif }
  parser -> position = POS_ENTITY ;
  do {
  if ( parser -> position != POS_COMPLETE ) status = parser_parse_entity ( parser ) ;
  if ( status == PARSE_INCOMPLETE_ENTITY ) {
  ok_on_close = TRUE ;
```

## [45] reveal_clean_5413_3960 | ineq_histogram_selectivity (debian) | cat=auth_access_or_path_validation (CWE-22/285/862)
- **IDs**: `reveal:train:5413` -> `reveal:train:3960` | **sim**: 0.9913 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Adds statistic_proc_security_check(vardata, opproc->fn_oid) before reading pg_statistic histogram values and invoking opproc on them, preventing unauthorized data leakage.
```diff
--- reveal:train:5413
+++ reveal:train:3960
@@ -2,11 +2,11 @@
  double hist_selec ;
  Oid hist_op ;
  Datum * values ;
  int nvalues ;
  hist_selec = - 1.0 ;
- if ( HeapTupleIsValid ( vardata -> statsTuple ) && get_attstatsslot ( vardata -> statsTuple , vardata -> atttype , vardata -> atttypmod , STATISTIC_KIND_HISTOGRAM , InvalidOid , & hist_op , & values , & nvalues , NULL , NULL ) ) {
+ if ( HeapTupleIsValid ( vardata -> statsTuple ) && statistic_proc_security_check ( vardata , opproc -> fn_oid ) && get_attstatsslot ( vardata -> statsTuple , vardata -> atttype , vardata -> atttypmod , STATISTIC_KIND_HISTOGRAM , InvalidOid , & hist_op , & values , & nvalues , NULL , NULL ) ) {
  if ( nvalues > 1 ) {
  double histfrac ;
  int lobound = 0 ;
  int hibound = nvalues ;
  bool have_end = false ;
```

## [46] reveal_clean_5429_17528 | mode (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:5429` -> `reveal:train:17528` | **sim**: 0.9971 | **sig_changed**: False | **old_acc**: False (bounds_check)
- **Summary**: Adds length lower-bound checks against explicit IV and tag lengths before subtracting from unsigned len in EVP_CTRL_AEAD_TLS1_AAD for AES-GCM and AES-CCM, preventing integer underflow.
```diff
--- reveal:train:5429
+++ reveal:train:17528
@@ -202,12 +202,16 @@
  case EVP_CTRL_AEAD_TLS1_AAD : if ( arg != EVP_AEAD_TLS1_AAD_LEN ) return 0 ;
  memcpy ( EVP_CIPHER_CTX_buf_noconst ( c ) , ptr , arg ) ;
  gctx -> tls_aad_len = arg ;
  {
  unsigned int len = EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] << 8 | EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] ;
+ if ( len < EVP_GCM_TLS_EXPLICIT_IV_LEN ) return 0 ;
  len -= EVP_GCM_TLS_EXPLICIT_IV_LEN ;
- if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) len -= EVP_GCM_TLS_TAG_LEN ;
+ if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) {
+ if ( len < EVP_GCM_TLS_TAG_LEN ) return 0 ;
+ len -= EVP_GCM_TLS_TAG_LEN ;
+ }
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] = len >> 8 ;
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] = len & 0xff ;
  }
  return EVP_GCM_TLS_TAG_LEN ;
  case EVP_CTRL_COPY : {
@@ -507,12 +511,16 @@
  case EVP_CTRL_AEAD_TLS1_AAD : if ( arg != EVP_AEAD_TLS1_AAD_LEN ) return 0 ;
  memcpy ( EVP_CIPHER_CTX_buf_noconst ( c ) , ptr , arg ) ;
  cctx -> tls_aad_len = arg ;
  {
  uint16_t len = EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] << 8 | EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] ;
+ if ( len < EVP_CCM_TLS_EXPLICIT_IV_LEN ) return 0 ;
  len -= EVP_CCM_TLS_EXPLICIT_IV_LEN ;
- if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) len -= cctx -> M ;
+ if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) {
+ if ( len < cctx -> M ) return 0 ;
+ len -= cctx -> M ;
+ }
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] = len >> 8 ;
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] = len & 0xff ;
  }
  return cctx -> M ;
  case EVP_CTRL_CCM_SET_IV_FIXED : if ( arg != EVP_CCM_TLS_FIXED_IV_LEN ) return 0 ;
```

## [47] reveal_clean_5499_5686 | imap_auth_gss (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:5499` -> `reveal:train:5686` | **sim**: 0.9958 | **sig_changed**: False | **old_acc**: True (size_clamped)
- **Summary**: Passes sizeof(buf2) to mutt_b64_decode when decoding server GSSAPI responses into fixed-size stack buffer buf2, preventing stack buffer overflow.
```diff
--- reveal:train:5499
+++ reveal:train:5686
@@ -55,11 +55,11 @@
  if ( rc != IMAP_CMD_RESPOND ) {
  mutt_debug ( 1 , "#1 Error receiving server response.\n" ) ;
  gss_release_name ( & min_stat , & target_name ) ;
  goto bail ;
  }
- request_buf . length = mutt_b64_decode ( buf2 , idata -> buf + 2 ) ;
+ request_buf . length = mutt_b64_decode ( buf2 , idata -> buf + 2 , sizeof ( buf2 ) ) ;
  request_buf . value = buf2 ;
  sec_token = & request_buf ;
  maj_stat = gss_init_sec_context ( & min_stat , GSS_C_NO_CREDENTIAL , & context , target_name , GSS_C_NO_OID , GSS_C_MUTUAL_FLAG | GSS_C_SEQUENCE_FLAG , 0 , GSS_C_NO_CHANNEL_BINDINGS , sec_token , NULL , & send_token , ( unsigned int * ) & cflags , NULL ) ;
  if ( maj_stat != GSS_S_COMPLETE && maj_stat != GSS_S_CONTINUE_NEEDED ) {
  print_gss_error ( maj_stat , min_stat ) ;
@@ -77,11 +77,11 @@
  while ( rc == IMAP_CMD_CONTINUE ) ;
  if ( rc != IMAP_CMD_RESPOND ) {
  mutt_debug ( 1 , "#2 Error receiving server response.\n" ) ;
  goto bail ;
  }
- request_buf . length = mutt_b64_decode ( buf2 , idata -> buf + 2 ) ;
+ request_buf . length = mutt_b64_decode ( buf2 , idata -> buf + 2 , sizeof ( buf2 ) ) ;
  request_buf . value = buf2 ;
  maj_stat = gss_unwrap ( & min_stat , context , & request_buf , & send_token , & cflags , & quality ) ;
  if ( maj_stat != GSS_S_COMPLETE ) {
  print_gss_error ( maj_stat , min_stat ) ;
  mutt_debug ( 2 , "Couldn't unwrap security level data\n" ) ;
```

## [48] reveal_clean_5593_14145 | X509_to_X509_REQ (debian) | cat=null_pointer_dereference (CWE-476)
- **IDs**: `reveal:train:5593` -> `reveal:train:14145` | **sim**: 0.9777 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Adds if (pktmp == NULL) goto err; after X509_get_pubkey(x) before passing pktmp to X509_REQ_set_pubkey, preventing NULL pointer dereference.
```diff
--- reveal:train:5593
+++ reveal:train:14145
@@ -13,10 +13,11 @@
  ri -> version -> data = ( unsigned char * ) OPENSSL_malloc ( 1 ) ;
  if ( ri -> version -> data == NULL ) goto err ;
  ri -> version -> data [ 0 ] = 0 ;
  if ( ! X509_REQ_set_subject_name ( ret , X509_get_subject_name ( x ) ) ) goto err ;
  pktmp = X509_get_pubkey ( x ) ;
+ if ( pktmp == NULL ) goto err ;
  i = X509_REQ_set_pubkey ( ret , pktmp ) ;
  EVP_PKEY_free ( pktmp ) ;
  if ( ! i ) goto err ;
  if ( pkey != NULL ) {
  if ( ! X509_REQ_sign ( ret , pkey , md ) ) goto err ;
```

## [49] reveal_clean_5595_16666 | ieee80211_radiotap_iterator_next (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:5595` -> `reveal:train:16666` | **sim**: 0.9734 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Validates _next_ns_data is non-NULL, resets it to NULL after transition, and checks ITERATOR_VALID(iterator, 0) to prevent NULL/out-of-bounds radiotap pointer dereference.
```diff
--- reveal:train:5595
+++ reveal:train:16666
@@ -21,12 +21,15 @@
  else {
  align = iterator -> current_namespace -> align_size [ iterator -> _arg_index ] . align ;
  size = iterator -> current_namespace -> align_size [ iterator -> _arg_index ] . size ;
  }
  if ( ! align ) {
+ if ( ! iterator -> _next_ns_data ) return - EINVAL ;
  iterator -> _arg = iterator -> _next_ns_data ;
  iterator -> current_namespace = NULL ;
+ iterator -> _next_ns_data = NULL ;
+ if ( ! ITERATOR_VALID ( iterator , 0 ) ) return - EINVAL ;
  goto next_entry ;
  }
  break ;
  }
  pad = ( int ) ( ( iterator -> _arg - ( unsigned char * ) iterator -> _rtheader ) & ( align - 1 ) ) ;
```

## [50] reveal_clean_5704_3731 | SPL_METHOD(SplDoublyLinkedList,offsetUnset) (debian) | cat=use_after_free_double_free (CWE-416/415)
- **IDs**: `reveal:train:5704` -> `reveal:train:3731` | **sim**: 0.9613 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Releases and clears intern->traverse_pointer when it points to the unset SplDoublyLinkedList element before freeing element data, preventing use-after-free.
```diff
--- reveal:train:5704
+++ reveal:train:3731
@@ -30,10 +30,14 @@
  }
  llist -> count -- ;
  if ( llist -> dtor ) {
  llist -> dtor ( element TSRMLS_CC ) ;
  }
+ if ( intern -> traverse_pointer == element ) {
+ SPL_LLIST_DELREF ( element ) ;
+ intern -> traverse_pointer = NULL ;
+ }
  zval_ptr_dtor ( ( zval * * ) & element -> data ) ;
  element -> data = NULL ;
  SPL_LLIST_DELREF ( element ) ;
  }
  else {
```

## [51] reveal_clean_5839_12447 | SPL_METHOD(SplFileObject,func_name) (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:5839` -> `reveal:train:12447` | **sim**: 0.9931 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Rejects length > INT_MAX in SplFileObject::fread before emalloc(length + 1) and php_stream_read, preventing signed int Z_STRLEN_P wraparound and out-of-bounds NUL write.
```diff
--- reveal:train:5839
+++ reveal:train:12447
@@ -188,10 +188,14 @@
  }
  if ( length <= 0 ) {
  php_error_docref ( NULL TSRMLS_CC , E_WARNING , "Length parameter must be greater than 0" ) ;
  RETURN_FALSE ;
  }
+ if ( length > INT_MAX ) {
+ php_error_docref ( NULL TSRMLS_CC , E_WARNING , "Length parameter must be no more than %d" , INT_MAX ) ;
+ RETURN_FALSE ;
+ }
  Z_STRVAL_P ( return_value ) = emalloc ( length + 1 ) ;
  Z_STRLEN_P ( return_value ) = php_stream_read ( intern -> u . file . stream , Z_STRVAL_P ( return_value ) , length ) ;
  Z_STRVAL_P ( return_value ) [ Z_STRLEN_P ( return_value ) ] = 0 ;
  Z_TYPE_P ( return_value ) = IS_STRING ;
  }
```

## [52] reveal_clean_6079_16095 | qemuAgentIORead (debian) | cat=infinite_loop_resource_exhaustion (CWE-835/400)
- **IDs**: `reveal:train:6079` -> `reveal:train:16095` | **sim**: 0.933 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Caps mon->bufferLength at QEMU_AGENT_MAX_RESPONSE before VIR_REALLOC_N in qemuAgentIORead, preventing unbounded memory allocation DoS.
```diff
--- reveal:train:6079
+++ reveal:train:16095
@@ -1,9 +1,13 @@
 static int qemuAgentIORead ( qemuAgentPtr mon ) {
  size_t avail = mon -> bufferLength - mon -> bufferOffset ;
  int ret = 0 ;
  if ( avail < 1024 ) {
+ if ( mon -> bufferLength >= QEMU_AGENT_MAX_RESPONSE ) {
+ virReportSystemError ( ERANGE , _ ( "No complete agent response found in %d bytes" ) , QEMU_AGENT_MAX_RESPONSE ) ;
+ return - 1 ;
+ }
  if ( VIR_REALLOC_N ( mon -> buffer , mon -> bufferLength + 1024 ) < 0 ) return - 1 ;
  mon -> bufferLength += 1024 ;
  avail += 1024 ;
  }
  while ( avail > 1 ) {
```

## [53] reveal_clean_6083_13424 | MDC2_Update (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:6083` -> `reveal:train:13424` | **sim**: 0.9905 | **sig_changed**: False | **old_acc**: False (code_modified)
- **Summary**: Rewrites i + len < MDC2_BLOCK as len < MDC2_BLOCK - i in MDC2_Update, preventing size_t addition overflow and subsequent heap buffer overflow in memcpy.
```diff
--- reveal:train:6083
+++ reveal:train:13424
@@ -1,10 +1,10 @@
 int MDC2_Update ( MDC2_CTX * c , const unsigned char * in , size_t len ) {
  size_t i , j ;
  i = c -> num ;
  if ( i != 0 ) {
- if ( i + len < MDC2_BLOCK ) {
+ if ( len < MDC2_BLOCK - i ) {
  memcpy ( & ( c -> data [ i ] ) , in , len ) ;
  c -> num += ( int ) len ;
  return 1 ;
  }
  else {
```

## [54] reveal_clean_6450_5707 | decodenetnum (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:6450` -> `reveal:train:5707` | **sim**: 0.9883 | **sig_changed**: False | **old_acc**: True (boundary_condition)
- **Summary**: Replaces fatal REQUIRE(strlen(num) < sizeof(name)) assertion with if (strlen(num) >= sizeof(name)) return 0, preventing assertion-abort DoS and bounding name[80].
```diff
--- reveal:train:6450
+++ reveal:train:5707
@@ -6,11 +6,13 @@
  const char * port_str ;
  char * pp ;
  char * np ;
  char name [ 80 ] ;
  REQUIRE ( num != NULL ) ;
- REQUIRE ( strlen ( num ) < sizeof ( name ) ) ;
+ if ( strlen ( num ) >= sizeof ( name ) ) {
+ return 0 ;
+ }
  port_str = NULL ;
  if ( '[' != num [ 0 ] ) {
  pp = strchr ( num , ':' ) ;
  if ( NULL == pp ) cp = num ;
  else if ( NULL != strchr ( pp + 1 , ':' ) ) cp = num ;
```

## [55] reveal_clean_6455_16649 | encode_msg (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:6455` -> `reveal:train:16649` | **sim**: 0.9885 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Adds if (len < j + msg->len + 1) return -1; check before memcpy(&payload[j], msg->buf, msg->len) to prevent out-of-bounds buffer write.
```diff
--- reveal:train:6455
+++ reveal:train:16649
@@ -84,10 +84,14 @@
  payload [ u ] = ( unsigned char ) ( ( k - u - 1 ) / 3 ) ;
  j = htons ( j ) ;
  memcpy ( & payload [ k + 1 ] , & j , 2 ) ;
  k += 3 ;
  j = ntohs ( j ) ;
+ if ( len < j + msg -> len + 1 ) {
+ LM_ERR ( "not enough space to encode sip message\n" ) ;
+ return - 1 ;
+ }
  memcpy ( & payload [ j ] , msg -> buf , msg -> len ) ;
  LM_DBG ( "msglen = %d,msg starts at %d\n" , msg -> len , j ) ;
  j = htons ( j ) ;
  memcpy ( & payload [ MSG_START_IDX ] , & j , 2 ) ;
  return GET_PAY_SIZE ( payload ) ;
```

## [56] reveal_clean_6594_11061 | cblk_destroy (debian) | cat=use_after_free_double_free (CWE-416/415)
- **IDs**: `reveal:train:6594` -> `reveal:train:11061` | **sim**: 0.8913 | **sig_changed**: False | **old_acc**: False (statement_added)
- **Summary**: Sets cblk->passes, stream, mqenc, data, and flags to NULL after freeing/closing inside if-guards in cblk_destroy, preventing double-free and dangling pointer reuse.
```diff
--- reveal:train:6594
+++ reveal:train:11061
@@ -6,19 +6,24 @@
  passno < cblk -> numpasses ;
  ++ passno , ++ pass ) {
  pass_destroy ( pass ) ;
  }
  jas_free ( cblk -> passes ) ;
+ cblk -> passes = NULL ;
  }
  if ( cblk -> stream ) {
  jas_stream_close ( cblk -> stream ) ;
+ cblk -> stream = NULL ;
  }
  if ( cblk -> mqenc ) {
  jpc_mqenc_destroy ( cblk -> mqenc ) ;
+ cblk -> mqenc = NULL ;
  }
  if ( cblk -> data ) {
  jas_seq2d_destroy ( cblk -> data ) ;
+ cblk -> data = NULL ;
  }
  if ( cblk -> flags ) {
  jas_seq2d_destroy ( cblk -> flags ) ;
+ cblk -> flags = NULL ;
  }
  }
```

## [57] reveal_clean_6677_349 | zrsdparams (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:6677` -> `reveal:train:349` | **sim**: 0.9268 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Adds operand stack count check, t_dictionary/t_null type validation before dict_* calls, and initializes AsyncRead and code in zrsdparams to prevent stack underflow and type confusion.
```diff
--- reveal:train:6677
+++ reveal:train:349
@@ -1,16 +1,20 @@
 static int zrsdparams ( i_ctx_t * i_ctx_p ) {
  os_ptr op = osp ;
  ref * pFilter ;
  ref * pDecodeParms ;
  int Intent = 0 ;
- bool AsyncRead ;
+ bool AsyncRead = false ;
  ref empty_array , filter1_array , parms1_array ;
  uint i ;
- int code ;
+ int code = 0 ;
+ if ( ref_stack_count ( & o_stack ) < 1 ) return_error ( gs_error_stackunderflow ) ;
+ if ( ! r_has_type ( op , t_dictionary ) && ! r_has_type ( op , t_null ) ) {
+ return_error ( gs_error_typecheck ) ;
+ }
  make_empty_array ( & empty_array , a_readonly ) ;
- if ( dict_find_string ( op , "Filter" , & pFilter ) > 0 ) {
+ if ( r_has_type ( op , t_dictionary ) && dict_find_string ( op , "Filter" , & pFilter ) > 0 ) {
  if ( ! r_is_array ( pFilter ) ) {
  if ( ! r_has_type ( pFilter , t_name ) ) return_error ( gs_error_typecheck ) ;
  make_array ( & filter1_array , a_readonly , 1 , pFilter ) ;
  pFilter = & filter1_array ;
  }
@@ -36,13 +40,13 @@
  if ( pDecodeParms ) {
  array_get ( imemory , pDecodeParms , ( long ) i , & dp ) ;
  if ( ! ( r_has_type ( & dp , t_dictionary ) || r_has_type ( & dp , t_null ) ) ) return_error ( gs_error_typecheck ) ;
  }
  }
- code = dict_int_param ( op , "Intent" , 0 , 3 , 0 , & Intent ) ;
+ if ( r_has_type ( op , t_dictionary ) ) code = dict_int_param ( op , "Intent" , 0 , 3 , 0 , & Intent ) ;
  if ( code < 0 && code != gs_error_rangecheck ) return code ;
- if ( ( code = dict_bool_param ( op , "AsyncRead" , false , & AsyncRead ) ) < 0 ) return code ;
+ if ( r_has_type ( op , t_dictionary ) ) if ( ( code = dict_bool_param ( op , "AsyncRead" , false , & AsyncRead ) ) < 0 ) return code ;
  push ( 1 ) ;
  op [ - 1 ] = * pFilter ;
  if ( pDecodeParms ) * op = * pDecodeParms ;
  else make_null ( op ) ;
  return 0 ;
```

## [58] reveal_clean_6842_9968 | mime_parser_parse (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:6842` -> `reveal:train:9968` | **sim**: 0.9942 | **sig_changed**: False | **old_acc**: True (condition_added)
- **Summary**: Rejects whitespace preceding ':' in HTTP header field names with PARSE_RESULT_ERROR instead of silently stripping it, preventing HTTP request smuggling.
```diff
--- reveal:train:6842
+++ reveal:train:9968
@@ -34,12 +34,12 @@
  colon = ( char * ) memchr ( line_c , ':' , ( line_e - line_c ) ) ;
  if ( ! colon ) {
  continue ;
  }
  field_name_last = colon - 1 ;
- while ( ( field_name_last >= field_name_first ) && is_ws ( * field_name_last ) ) {
- -- field_name_last ;
+ if ( ( field_name_last >= field_name_first ) && is_ws ( * field_name_last ) ) {
+ return PARSE_RESULT_ERROR ;
  }
  field_value_first = colon + 1 ;
  while ( ( field_value_first < line_e ) && is_ws ( * field_value_first ) ) {
  ++ field_value_first ;
  }
```

## [59] reveal_clean_6879_8094 | cState_space_set (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:6879` -> `reveal:train:8094` | **sim**: 0.9815 | **sig_changed**: False | **old_acc**: False (argument_changed)
- **Summary**: Replaces strdup(RSTRING_PTR(space)) with fstrndup(RSTRING_PTR(space), len) so allocation size matches state->space_len despite embedded NULs or non-NUL-terminated strings.
```diff
--- reveal:train:6879
+++ reveal:train:8094
@@ -10,10 +10,10 @@
  state -> space_len = 0 ;
  }
  }
  else {
  if ( state -> space ) ruby_xfree ( state -> space ) ;
- state -> space = strdup ( RSTRING_PTR ( space ) ) ;
+ state -> space = fstrndup ( RSTRING_PTR ( space ) , len ) ;
  state -> space_len = len ;
  }
  return Qnil ;
  }
```

## [60] reveal_clean_6969_17828 | cState_array_nl_set (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:6969` -> `reveal:train:17828` | **sim**: 0.9804 | **sig_changed**: False | **old_acc**: False (argument_changed)
- **Summary**: Replaces strdup(RSTRING_PTR(array_nl)) with fstrndup(RSTRING_PTR(array_nl), len) so allocation size matches state->array_nl_len despite embedded NULs or non-NUL-terminated strings.
```diff
--- reveal:train:6969
+++ reveal:train:17828
@@ -9,10 +9,10 @@
  state -> array_nl = NULL ;
  }
  }
  else {
  if ( state -> array_nl ) ruby_xfree ( state -> array_nl ) ;
- state -> array_nl = strdup ( RSTRING_PTR ( array_nl ) ) ;
+ state -> array_nl = fstrndup ( RSTRING_PTR ( array_nl ) , len ) ;
  state -> array_nl_len = len ;
  }
  return Qnil ;
  }
```

## [61] reveal_clean_6978_16388 | mode (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:6978` -> `reveal:train:16388` | **sim**: 0.9979 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Adds len < EVP_GCM_TLS_EXPLICIT_IV_LEN and len < EVP_GCM_TLS_TAG_LEN bounds checks before unsigned subtraction in aes_gcm_ctrl, preventing integer underflow.
```diff
--- reveal:train:6978
+++ reveal:train:16388
@@ -202,12 +202,16 @@
  case EVP_CTRL_AEAD_TLS1_AAD : if ( arg != EVP_AEAD_TLS1_AAD_LEN ) return 0 ;
  memcpy ( EVP_CIPHER_CTX_buf_noconst ( c ) , ptr , arg ) ;
  gctx -> tls_aad_len = arg ;
  {
  unsigned int len = EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] << 8 | EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] ;
+ if ( len < EVP_GCM_TLS_EXPLICIT_IV_LEN ) return 0 ;
  len -= EVP_GCM_TLS_EXPLICIT_IV_LEN ;
- if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) len -= EVP_GCM_TLS_TAG_LEN ;
+ if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) {
+ if ( len < EVP_GCM_TLS_TAG_LEN ) return 0 ;
+ len -= EVP_GCM_TLS_TAG_LEN ;
+ }
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] = len >> 8 ;
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] = len & 0xff ;
  }
  return EVP_GCM_TLS_TAG_LEN ;
  case EVP_CTRL_COPY : {
```

## [62] reveal_clean_7204_5640 | tcmpt_destroy (debian) | cat=use_after_free_double_free (CWE-416/415)
- **IDs**: `reveal:train:7204` -> `reveal:train:5640` | **sim**: 0.9118 | **sig_changed**: False | **old_acc**: False (statement_added)
- **Summary**: Sets tcmpt->rlvls, data, and tsfb to NULL after freeing/destroying inside if-guards in tcmpt_destroy, preventing double-free and dangling pointer reuse.
```diff
--- reveal:train:7204
+++ reveal:train:5640
@@ -6,13 +6,16 @@
  rlvlno < tcmpt -> numrlvls ;
  ++ rlvlno , ++ rlvl ) {
  rlvl_destroy ( rlvl ) ;
  }
  jas_free ( tcmpt -> rlvls ) ;
+ tcmpt -> rlvls = NULL ;
  }
  if ( tcmpt -> data ) {
  jas_seq2d_destroy ( tcmpt -> data ) ;
+ tcmpt -> data = NULL ;
  }
  if ( tcmpt -> tsfb ) {
  jpc_tsfb_destroy ( tcmpt -> tsfb ) ;
+ tcmpt -> tsfb = NULL ;
  }
  }
```

## [63] reveal_clean_7353_14118 | cState_indent_set (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:7353` -> `reveal:train:14118` | **sim**: 0.9815 | **sig_changed**: False | **old_acc**: False (argument_changed)
- **Summary**: Replaces strdup(RSTRING_PTR(indent)) with fstrndup(RSTRING_PTR(indent), len) so allocation size matches state->indent_len despite embedded NULs or non-NUL-terminated strings.
```diff
--- reveal:train:7353
+++ reveal:train:14118
@@ -10,10 +10,10 @@
  state -> indent_len = 0 ;
  }
  }
  else {
  if ( state -> indent ) ruby_xfree ( state -> indent ) ;
- state -> indent = strdup ( RSTRING_PTR ( indent ) ) ;
+ state -> indent = fstrndup ( RSTRING_PTR ( indent ) , len ) ;
  state -> indent_len = len ;
  }
  return Qnil ;
  }
```

## [64] reveal_clean_7622_17982 | mode (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:7622` -> `reveal:train:17982` | **sim**: 0.9979 | **sig_changed**: False | **old_acc**: False (bounds_check)
- **Summary**: Adds bounds checks verifying len >= EVP_GCM_TLS_EXPLICIT_IV_LEN and len >= EVP_GCM_TLS_TAG_LEN before subtracting from unsigned int len in EVP_CTRL_AEAD_TLS1_AAD.
```diff
--- reveal:train:7622
+++ reveal:train:17982
@@ -202,12 +202,16 @@
  case EVP_CTRL_AEAD_TLS1_AAD : if ( arg != EVP_AEAD_TLS1_AAD_LEN ) return 0 ;
  memcpy ( EVP_CIPHER_CTX_buf_noconst ( c ) , ptr , arg ) ;
  gctx -> tls_aad_len = arg ;
  {
  unsigned int len = EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] << 8 | EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] ;
+ if ( len < EVP_GCM_TLS_EXPLICIT_IV_LEN ) return 0 ;
  len -= EVP_GCM_TLS_EXPLICIT_IV_LEN ;
- if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) len -= EVP_GCM_TLS_TAG_LEN ;
+ if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) {
+ if ( len < EVP_GCM_TLS_TAG_LEN ) return 0 ;
+ len -= EVP_GCM_TLS_TAG_LEN ;
+ }
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] = len >> 8 ;
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] = len & 0xff ;
  }
  return EVP_GCM_TLS_TAG_LEN ;
  case EVP_CTRL_COPY : {
```

## [65] reveal_clean_7667_7420 | srec_scan (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:7667` -> `reveal:train:7420` | **sim**: 0.9716 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Validates bytes >= min_bytes (3, 4, or 5 by S-record type) before decrementing unsigned int bytes, preventing integer underflow and out-of-bounds buffer reads.
```diff
--- reveal:train:7667
+++ reveal:train:7420
@@ -90,11 +90,11 @@
  }
  break ;
  case 'S' : {
  file_ptr pos ;
  char hdr [ 3 ] ;
- unsigned int bytes ;
+ unsigned int bytes , min_bytes ;
  bfd_vma address ;
  bfd_byte * data ;
  unsigned char check_sum ;
  pos = bfd_tell ( abfd ) - 1 ;
  if ( bfd_bread ( hdr , ( bfd_size_type ) 3 , abfd ) != 3 ) goto error_return ;
@@ -103,17 +103,25 @@
  else c = hdr [ 2 ] ;
  srec_bad_byte ( abfd , lineno , c , error ) ;
  goto error_return ;
  }
  check_sum = bytes = HEX ( hdr + 1 ) ;
+ min_bytes = 3 ;
+ if ( hdr [ 0 ] == '2' || hdr [ 0 ] == '8' ) min_bytes = 4 ;
+ else if ( hdr [ 0 ] == '3' || hdr [ 0 ] == '7' ) min_bytes = 5 ;
+ if ( bytes < min_bytes ) {
+ ( * _bfd_error_handler ) ( _ ( "%B:%d: byte count %d too small\n" ) , abfd , lineno , bytes ) ;
+ bfd_set_error ( bfd_error_bad_value ) ;
+ goto error_return ;
+ }
  if ( bytes * 2 > bufsize ) {
  if ( buf != NULL ) free ( buf ) ;
  buf = ( bfd_byte * ) bfd_malloc ( ( bfd_size_type ) bytes * 2 ) ;
  if ( buf == NULL ) goto error_return ;
  bufsize = bytes * 2 ;
  }
- if ( bytes == 0 || bfd_bread ( buf , ( bfd_size_type ) bytes * 2 , abfd ) != bytes * 2 ) goto error_return ;
+ if ( bfd_bread ( buf , ( bfd_size_type ) bytes * 2 , abfd ) != bytes * 2 ) goto error_return ;
  -- bytes ;
  address = 0 ;
  data = buf ;
  switch ( hdr [ 0 ] ) {
  case '0' : case '5' : sec = NULL ;
```

## [66] reveal_clean_7912_15054 | Type_MLU_Read (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:7912` -> `reveal:train:15054` | **sim**: 0.9835 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Checks (Offset + Len) > SizeOfTag + 8 in Type_MLU_Read before computing string bounds and allocating/reading tag memory.
```diff
--- reveal:train:7912
+++ reveal:train:15054
@@ -24,10 +24,11 @@
  if ( ! _cmsReadUInt16Number ( io , & mlu -> Entries [ i ] . Language ) ) goto Error ;
  if ( ! _cmsReadUInt16Number ( io , & mlu -> Entries [ i ] . Country ) ) goto Error ;
  if ( ! _cmsReadUInt32Number ( io , & Len ) ) goto Error ;
  if ( ! _cmsReadUInt32Number ( io , & Offset ) ) goto Error ;
  if ( Offset < ( SizeOfHeader + 8 ) ) goto Error ;
+ if ( ( Offset + Len ) > SizeOfTag + 8 ) goto Error ;
  BeginOfThisString = Offset - SizeOfHeader - 8 ;
  mlu -> Entries [ i ] . Len = ( Len * sizeof ( wchar_t ) ) / sizeof ( cmsUInt16Number ) ;
  mlu -> Entries [ i ] . StrW = ( BeginOfThisString * sizeof ( wchar_t ) ) / sizeof ( cmsUInt16Number ) ;
  EndOfThisString = BeginOfThisString + Len ;
  if ( EndOfThisString > LargestPosition ) LargestPosition = EndOfThisString ;
```

## [67] reveal_clean_7958_226 | rb_dlhandle_initialize (debian) | cat=auth_access_or_path_validation (CWE-22/285/862)
- **IDs**: `reveal:train:7958` -> `reveal:train:226` | **sim**: 0.9926 | **sig_changed**: False | **old_acc**: False (call_target_changed)
- **Summary**: Replaces StringValuePtr(lib) with SafeStringValuePtr(lib) so tainted/unsafe Ruby strings cannot be passed directly to dlopen.
```diff
--- reveal:train:7958
+++ reveal:train:226
@@ -7,14 +7,14 @@
  const char * err ;
  switch ( rb_scan_args ( argc , argv , "02" , & lib , & flag ) ) {
  case 0 : clib = NULL ;
  cflag = RTLD_LAZY | RTLD_GLOBAL ;
  break ;
- case 1 : clib = NIL_P ( lib ) ? NULL : StringValuePtr ( lib ) ;
+ case 1 : clib = NIL_P ( lib ) ? NULL : SafeStringValuePtr ( lib ) ;
  cflag = RTLD_LAZY | RTLD_GLOBAL ;
  break ;
- case 2 : clib = NIL_P ( lib ) ? NULL : StringValuePtr ( lib ) ;
+ case 2 : clib = NIL_P ( lib ) ? NULL : SafeStringValuePtr ( lib ) ;
  cflag = NUM2INT ( flag ) ;
  break ;
  default : rb_bug ( "rb_dlhandle_new" ) ;
  }
  ptr = dlopen ( clib , cflag ) ;
```

## [68] reveal_clean_8059_2463 | evhttp_send_reply_end (chrome) | cat=null_pointer_dereference (CWE-476)
- **IDs**: `reveal:train:8059` -> `reveal:train:2463` | **sim**: 0.9041 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Checks if evcon == NULL in evhttp_send_reply_end, freeing req and returning early before dereferencing evcon fields.
```diff
--- reveal:train:8059
+++ reveal:train:2463
@@ -1,7 +1,12 @@
 void evhttp_send_reply_end ( struct evhttp_request * req ) {
  struct evhttp_connection * evcon = req -> evcon ;
+ if ( evcon == NULL ) {
+ evhttp_request_free ( req ) ;
+ return ;
+ }
+ req -> userdone = 1 ;
  if ( req -> chunked ) {
  evbuffer_add ( req -> evcon -> output_buffer , "0\r\n\r\n" , 5 ) ;
  evhttp_write_buffer ( req -> evcon , evhttp_send_done , NULL ) ;
  req -> chunked = 0 ;
  }
```

## [69] reveal_clean_8263_10618 | authenticate_nss_2_3 (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:8263` -> `reveal:train:10618` | **sim**: 0.8989 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Rejects messages with *buf_len <= hash_len[...] in authenticate_nss_2_3 before computing negative datalen and reading buf + datalen out of bounds.
```diff
--- reveal:train:8263
+++ reveal:train:10618
@@ -1,9 +1,13 @@
 static int authenticate_nss_2_3 ( struct crypto_instance * instance , unsigned char * buf , int * buf_len ) {
  if ( hash_to_nss [ instance -> crypto_hash_type ] ) {
  unsigned char tmp_hash [ hash_len [ instance -> crypto_hash_type ] ] ;
  int datalen = * buf_len - hash_len [ instance -> crypto_hash_type ] ;
+ if ( * buf_len <= hash_len [ instance -> crypto_hash_type ] ) {
+ log_printf ( instance -> log_level_security , "Received message is too short... ignoring" ) ;
+ return - 1 ;
+ }
  if ( calculate_nss_hash ( instance , buf , datalen , tmp_hash ) < 0 ) {
  return - 1 ;
  }
  if ( memcmp ( tmp_hash , buf + datalen , hash_len [ instance -> crypto_hash_type ] ) != 0 ) {
  log_printf ( instance -> log_level_error , "Digest does not match" ) ;
```

## [70] reveal_clean_8344_3375 | key_reject_and_link (debian) | cat=uninitialized_memory (CWE-457/908)
- **IDs**: `reveal:train:8344` -> `reveal:train:3375` | **sim**: 0.9927 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Guards __key_link_end with link_ret == 0 in key_reject_and_link so uninitialized edit is not passed when __key_link_begin fails.
```diff
--- reveal:train:8344
+++ reveal:train:3375
@@ -24,9 +24,9 @@
  ret = 0 ;
  if ( keyring && link_ret == 0 ) __key_link ( key , & edit ) ;
  if ( authkey ) key_revoke ( authkey ) ;
  }
  mutex_unlock ( & key_construction_mutex ) ;
- if ( keyring ) __key_link_end ( keyring , & key -> index_key , edit ) ;
+ if ( keyring && link_ret == 0 ) __key_link_end ( keyring , & key -> index_key , edit ) ;
  if ( awaken ) wake_up_bit ( & key -> flags , KEY_FLAG_USER_CONSTRUCT ) ;
  return ret == 0 ? link_ret : ret ;
  }
```

## [71] reveal_clean_8440_5623 | dissect_mac_fdd_fach (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:8440` -> `reveal:train:5623` | **sim**: 0.9886 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Rejects reserved 4-bit c_t == 15 in dissect_mac_fdd_fach before indexing lchId_rlc_map[c_t + 1] and lchId_type_table[c_t + 1] out of bounds.
```diff
--- reveal:train:8440
+++ reveal:train:5623
@@ -37,10 +37,14 @@
  PROTO_ITEM_SET_GENERATED ( channel_type ) ;
  next_tvb = tvb_new_subset_remaining ( tvb , 1 ) ;
  call_dissector_with_data ( rlc_ccch_handle , next_tvb , pinfo , tree , data ) ;
  break ;
  case TCTF_DCCH_DTCH_FACH_FDD : c_t = tvb_get_bits8 ( tvb , bitoffs - 4 , 4 ) ;
+ if ( c_t == 15 ) {
+ expert_add_info ( pinfo , NULL , & ei_mac_reserved_c_t ) ;
+ break ;
+ }
  rlcinf -> mode [ fpinf -> cur_tb ] = lchId_rlc_map [ c_t + 1 ] ;
  macinf -> content [ fpinf -> cur_tb ] = lchId_type_table [ c_t + 1 ] ;
  switch ( macinf -> content [ fpinf -> cur_tb ] ) {
  case MAC_CONTENT_DCCH : proto_item_append_text ( ti , " (DCCH)" ) ;
  channel_type = proto_tree_add_uint ( fach_tree , hf_mac_channel , tvb , 0 , 0 , MAC_DCCH ) ;
```

## [72] reveal_clean_8499_1575 | xsltAttrTemplateProcess (chrome) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:8499` -> `reveal:train:1575` | **sim**: 0.9946 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Validates target->type == XML_ELEMENT_NODE in xsltAttrTemplateProcess before accessing element-specific target->properties, preventing type confusion.
```diff
--- reveal:train:8499
+++ reveal:train:1575
@@ -1,9 +1,9 @@
 xmlAttrPtr xsltAttrTemplateProcess ( xsltTransformContextPtr ctxt , xmlNodePtr target , xmlAttrPtr attr ) {
  const xmlChar * value ;
  xmlAttrPtr ret ;
- if ( ( ctxt == NULL ) || ( attr == NULL ) || ( target == NULL ) ) return ( NULL ) ;
+ if ( ( ctxt == NULL ) || ( attr == NULL ) || ( target == NULL ) || ( target -> type != XML_ELEMENT_NODE ) ) return ( NULL ) ;
  if ( attr -> type != XML_ATTRIBUTE_NODE ) return ( NULL ) ;
  # ifdef XSLT_REFACTORED if ( attr -> psvi == xsltXSLTAttrMarker ) return ( NULL ) ;
  # else if ( ( attr -> ns != NULL ) && xmlStrEqual ( attr -> ns -> href , XSLT_NAMESPACE ) ) return ( NULL ) ;
  # endif if ( attr -> children != NULL ) {
  if ( ( attr -> children -> type != XML_TEXT_NODE ) || ( attr -> children -> next != NULL ) ) {
```

## [73] reveal_clean_8639_2154 | parse_VariantCol (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:8639` -> `reveal:train:2154` | **sim**: 0.9471 | **sig_changed**: True | **old_acc**: True (bounds_check)
- **Summary**: Replaces DISSECTOR_ASSERT(vt_type != NULL) on packet-derived variant type with an explicit NULL check and THROW_FORMATTED to prevent remote assertion crash.
```diff
--- reveal:train:8639
+++ reveal:train:2154
@@ -1,8 +1,8 @@
-static int parse_VariantCol ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , guint64 base_address , guint32 length _U_ , gboolean is_64bit , struct CRowVariant * variant , const char * fmt , ... ) {
+static int parse_VariantCol ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , guint64 base_address , guint32 length _U_ , gboolean is_64bit , struct CRowVariant * variant , const char * fmt , ... ) {
  proto_tree * tree ;
- proto_item * item ;
+ proto_item * item , * ti_type ;
  va_list ap ;
  struct vtype_data * vt_type ;
  const char * modifier = "" , * txt ;
  int size ;
  guint16 vtype_high ;
@@ -10,11 +10,10 @@
  txt = wmem_strdup_vprintf ( wmem_packet_scope ( ) , fmt , ap ) ;
  va_end ( ap ) ;
  tree = proto_tree_add_subtree ( parent_tree , tvb , offset , 0 , ett_CRowVariant , & item , txt ) ;
  variant -> vtype = tvb_get_letohs ( tvb , offset ) ;
  vt_type = vType_get_type ( ( enum vType ) variant -> vtype ) ;
- DISSECTOR_ASSERT ( vt_type != NULL ) ;
  vtype_high = ( variant -> vtype & 0xFF00 ) ;
  if ( vtype_high ) {
  if ( vtype_high == VT_VECTOR ) {
  modifier = "|VT_VECTOR" ;
  }
@@ -23,21 +22,28 @@
  }
  else {
  modifier = "|Unknown, possibly error" ;
  }
  }
+ if ( vt_type == NULL ) {
+ ti_type = proto_tree_add_string ( tree , hf_mswsp_ctablecolumn_vtype , tvb , offset , 4 , "Unknown variant column type" ) ;
+ expert_add_info ( pinfo , ti_type , & ei_mswsp_invalid_variant_type ) ;
+ offset += 2 ;
+ THROW_FORMATTED ( ReportedBoundsError , "Unknown variant column type%s" , modifier ) ;
+ return offset ;
+ }
  proto_tree_add_string_format_value ( tree , hf_mswsp_rowvariant_vtype , tvb , offset , 2 , vt_type -> str , "%s%s" , vt_type -> str , modifier ) ;
  offset += 2 ;
  proto_tree_add_item ( tree , hf_mswsp_rowvariant_reserved1 , tvb , offset , 2 , ENC_LITTLE_ENDIAN ) ;
  variant -> reserved1 = tvb_get_letohs ( tvb , offset ) ;
  offset += 2 ;
  proto_tree_add_item ( tree , hf_mswsp_rowvariant_reserved2 , tvb , offset , 4 , ENC_LITTLE_ENDIAN ) ;
  variant -> reserved2 = tvb_get_letohl ( tvb , offset ) ;
  offset += 4 ;
  size = get_fixed_vtype_dataize ( ( enum vType ) ( variant -> vtype & 0x00FF ) ) ;
  if ( vtype_high == VT_VECTOR || vtype_high == VT_ARRAY ) {
- offset = parse_VariantColVector ( tvb , offset , tree , base_address , is_64bit , variant ) ;
+ offset = parse_VariantColVector ( tvb , offset , tree , base_address , is_64bit , variant , vt_type ) ;
  }
  else {
  wmem_strbuf_t * strbuf = wmem_strbuf_new ( wmem_packet_scope ( ) , "" ) ;
  if ( size != - 1 ) {
  const char * desc = vt_type -> str ;
```

## [74] reveal_clean_8765_1528 | sig_message_public (debian) | cat=null_pointer_dereference (CWE-476)
- **IDs**: `reveal:train:8765` -> `reveal:train:1528` | **sim**: 0.956 | **sig_changed**: False | **old_acc**: False (call_added)
- **Summary**: Adds g_return_if_fail(nick != NULL) at entry to sig_message_public before CHANNEL_LAST_MSG_ADD dereferences nick.
```diff
--- reveal:train:8765
+++ reveal:train:1528
@@ -1,8 +1,9 @@
 static void sig_message_public ( SERVER_REC * server , const char * msg , const char * nick , const char * address , const char * target ) {
  CHANNEL_REC * channel ;
  int own ;
+ g_return_if_fail ( nick != NULL ) ;
  channel = channel_find ( server , target ) ;
  if ( channel != NULL ) {
  own = nick_match_msg ( channel , msg , server -> nick ) ;
  CHANNEL_LAST_MSG_ADD ( channel , nick , own ) ;
  }
```

## [75] reveal_clean_8841_14500 | kadm5_create_principal_3 (debian) | cat=null_pointer_dereference (CWE-476)
- **IDs**: `reveal:train:8841` -> `reveal:train:14500` | **sim**: 0.9823 | **sig_changed**: False | **old_acc**: False (null_check)
- **Summary**: Moves entry == NULL check prior to entry->n_key_data dereference and adds entry->policy == NULL validation when KADM5_POLICY is set.
```diff
--- reveal:train:8841
+++ reveal:train:14500
@@ -12,15 +12,16 @@
  int new_n_ks_tuple = 0 ;
  krb5_key_salt_tuple * new_ks_tuple = NULL ;
  CHECK_HANDLE ( server_handle ) ;
  krb5_clear_error_message ( handle -> context ) ;
  check_1_6_dummy ( entry , mask , n_ks_tuple , ks_tuple , & password ) ;
+ if ( entry == NULL ) return EINVAL ;
  if ( ! ( mask & KADM5_PRINCIPAL ) || ( mask & KADM5_MOD_NAME ) || ( mask & KADM5_MOD_TIME ) || ( mask & KADM5_LAST_PWD_CHANGE ) || ( mask & KADM5_MKVNO ) || ( mask & KADM5_AUX_ATTRIBUTES ) || ( mask & KADM5_LAST_SUCCESS ) || ( mask & KADM5_LAST_FAILED ) || ( mask & KADM5_FAIL_AUTH_COUNT ) ) return KADM5_BAD_MASK ;
  if ( ( mask & KADM5_KEY_DATA ) && entry -> n_key_data != 0 ) return KADM5_BAD_MASK ;
+ if ( ( mask & KADM5_POLICY ) && entry -> policy == NULL ) return KADM5_BAD_MASK ;
  if ( ( mask & KADM5_POLICY ) && ( mask & KADM5_POLICY_CLR ) ) return KADM5_BAD_MASK ;
  if ( ( mask & ~ ALL_PRINC_MASK ) ) return KADM5_BAD_MASK ;
- if ( entry == NULL ) return EINVAL ;
  ret = kdb_get_entry ( handle , entry -> principal , & kdb , & adb ) ;
  switch ( ret ) {
  case KADM5_UNK_PRINC : break ;
  case 0 : kdb_free_entry ( handle , kdb , & adb ) ;
  return KADM5_DUP ;
```

## [76] reveal_clean_8879_10686 | dump_tablespaces (debian) | cat=format_string_or_injection (CWE-134/78/89)
- **IDs**: `reveal:train:8879` -> `reveal:train:10686` | **sim**: 0.9957 | **sig_changed**: False | **old_acc**: False (call_added)
- **Summary**: Sanitizes row[0] with fix_for_comment() before printing SQL comments in dump_tablespaces, preventing comment-breakout SQL injection.
```diff
--- reveal:train:8879
+++ reveal:train:10686
@@ -28,11 +28,11 @@
  }
  buf [ 0 ] = 0 ;
  while ( ( row = mysql_fetch_row ( tableres ) ) ) {
  if ( strcmp ( buf , row [ 0 ] ) != 0 ) first = 1 ;
  if ( first ) {
- print_comment ( md_result_file , 0 , "\n--\n-- Logfile group: %s\n--\n" , row [ 0 ] ) ;
+ print_comment ( md_result_file , 0 , "\n--\n-- Logfile group: %s\n--\n" , fix_for_comment ( row [ 0 ] ) ) ;
  fprintf ( md_result_file , "\nCREATE" ) ;
  }
  else {
  fprintf ( md_result_file , "\nALTER" ) ;
  }
@@ -65,11 +65,11 @@
  }
  buf [ 0 ] = 0 ;
  while ( ( row = mysql_fetch_row ( tableres ) ) ) {
  if ( strcmp ( buf , row [ 0 ] ) != 0 ) first = 1 ;
  if ( first ) {
- print_comment ( md_result_file , 0 , "\n--\n-- Tablespace: %s\n--\n" , row [ 0 ] ) ;
+ print_comment ( md_result_file , 0 , "\n--\n-- Tablespace: %s\n--\n" , fix_for_comment ( row [ 0 ] ) ) ;
  fprintf ( md_result_file , "\nCREATE" ) ;
  }
  else {
  fprintf ( md_result_file , "\nALTER" ) ;
  }
```

## [77] reveal_clean_8985_14916 | rfc2231_parse (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:8985` -> `reveal:train:14916` | **sim**: 0.9986 | **sig_changed**: False | **old_acc**: True (boundary_condition)
- **Summary**: Changes ctx->data == ctx->end to ctx->data >= ctx->end before advancing ctx->data in rfc2231_parse, preventing out-of-bounds buffer traversal.
```diff
--- reveal:train:8985
+++ reveal:train:14916
@@ -12,11 +12,11 @@
  t_array_init ( & result , 8 ) ;
  t_array_init ( & rfc2231_params_arr , 8 ) ;
  while ( ( ret = rfc822_parse_content_param ( ctx , & key , & value ) ) != 0 ) {
  if ( ret < 0 ) {
  broken = TRUE ;
- if ( ctx -> data == ctx -> end ) break ;
+ if ( ctx -> data >= ctx -> end ) break ;
  ctx -> data ++ ;
  continue ;
  }
  p = strchr ( key , '*' ) ;
  if ( p != NULL ) {
```

## [78] reveal_clean_9060_5507 | unupack (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:9060` -> `reveal:train:5507` | **sim**: 0.9883 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Validates loc_edi <= end_edi before calling unupack399 and computing end_edi - loc_edi, preventing inverted buffer bounds and underflow.
```diff
--- reveal:train:9060
+++ reveal:train:5507
@@ -99,14 +99,20 @@
  ( unsigned int ) j < count ;
  j ++ , loc_edi += 4 ) cli_writeint32 ( loc_edi , 0x400 ) ;
  loc_edi = dest + cli_readint32 ( loc_esi + 0xc ) - vma ;
  if ( upack_version == UPACK_0297729 ) loc_edi = dest + vma - base ;
  pushed_esi = loc_edi ;
- end_edi = dest + cli_readint32 ( loc_esi + 0x34 ) - vma ;
  if ( upack_version == UPACK_0297729 ) {
  end_edi = dest + cli_readint32 ( loc_esi + 0x64 ) - vma ;
  save3 = cli_readint32 ( loc_esi + 0x40 ) ;
+ }
+ else {
+ end_edi = dest + cli_readint32 ( loc_esi + 0x34 ) - vma ;
+ }
+ if ( loc_edi > end_edi ) {
+ cli_debug ( "Upack: loc_edi > end_edi breaks cli_rebuildpe() bb#11216\n" ) ;
+ return - 1 ;
  }
  cli_dbgmsg ( "Upack: data initialized, before upack lzma call!\n" ) ;
  if ( ( ret = ( uint32_t ) unupack399 ( dest , dsize , 0 , loc_ebx , 0 , loc_edi , end_edi , shlsize , paddr ) ) == 0xffffffff ) return - 1 ;
  }
  else {
@@ -228,10 +234,14 @@
  loc_ecx = 0 ;
  loc_esi += 4 ;
  end_edi = dest + cli_readint32 ( loc_esi - 0x28 ) - base ;
  loc_esi = save_edi ;
  }
+ if ( loc_edi > end_edi ) {
+ cli_debug ( "Upack(alt begin): loc_edi > end_edi breaks cli_rebuildpe() bb#11216\n" ) ;
+ return - 1 ;
+ }
  cli_dbgmsg ( "Upack: data initialized, before upack lzma call!\n" ) ;
  if ( ( ret = ( uint32_t ) unupack399 ( dest , dsize , loc_ecx , loc_ebx , loc_ecx , loc_edi , end_edi , shlsize , paddr ) ) == 0xffffffff ) return - 1 ;
  if ( upack_version == UPACK_399 ) save3 = cli_readint32 ( loc_esi + 0x40 ) ;
  else if ( upack_version == UPACK_11_12 ) save3 = cli_readint32 ( dest + vma + ep + 0x174 ) ;
  }
```

## [79] reveal_clean_9115_11719 | scalararraysel_containment (debian) | cat=auth_access_or_path_validation (CWE-22/285/862)
- **IDs**: `reveal:train:9115` -> `reveal:train:11719` | **sim**: 0.9908 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Enforces statistic_proc_security_check(&vardata, cmpfunc->fn_oid) before using pg_statistic values with user-accessible operators, preventing privilege bypass.
```diff
--- reveal:train:9115
+++ reveal:train:11719
@@ -23,11 +23,11 @@
  ReleaseVariableStats ( vardata ) ;
  return - 1.0 ;
  }
  cmpfunc = & typentry -> cmp_proc_finfo ;
  if ( ! isEquality ) useOr = ! useOr ;
- if ( HeapTupleIsValid ( vardata . statsTuple ) ) {
+ if ( HeapTupleIsValid ( vardata . statsTuple ) && statistic_proc_security_check ( & vardata , cmpfunc -> fn_oid ) ) {
  Form_pg_statistic stats ;
  Datum * values ;
  int nvalues ;
  float4 * numbers ;
  int nnumbers ;
```

## [80] reveal_clean_9132_15892 | cState_space_before_set (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:9132` -> `reveal:train:15892` | **sim**: 0.9815 | **sig_changed**: False | **old_acc**: False (argument_changed)
- **Summary**: Replaces strdup with fstrndup(..., len) so state->space_before matches RSTRING_LEN even when embedded NUL bytes are present, preventing heap out-of-bounds reads.
```diff
--- reveal:train:9132
+++ reveal:train:15892
@@ -10,10 +10,10 @@
  state -> space_before_len = 0 ;
  }
  }
  else {
  if ( state -> space_before ) ruby_xfree ( state -> space_before ) ;
- state -> space_before = strdup ( RSTRING_PTR ( space_before ) ) ;
+ state -> space_before = fstrndup ( RSTRING_PTR ( space_before ) , len ) ;
  state -> space_before_len = len ;
  }
  return Qnil ;
  }
```

## [81] reveal_clean_9185_6597 | cgroupfs_mount_cgroup (debian) | cat=auth_access_or_path_validation (CWE-22/285/862)
- **IDs**: `reveal:train:9185` -> `reveal:train:6597` | **sim**: 0.9981 | **sig_changed**: False | **old_acc**: False (argument_changed)
- **Summary**: Replaces raw mount() with safe_mount(..., root) in cgroupfs_mount_cgroup to prevent symlink traversal escapes outside container root.
```diff
--- reveal:train:9185
+++ reveal:train:6597
@@ -19,11 +19,11 @@
  return false ;
  }
  path = calloc ( 1 , bufsz ) ;
  if ( ! path ) return false ;
  snprintf ( path , bufsz , "%s/sys/fs/cgroup" , root ) ;
- r = mount ( "cgroup_root" , path , "tmpfs" , MS_NOSUID | MS_NODEV | MS_NOEXEC | MS_RELATIME , "size=10240k,mode=755" ) ;
+ r = safe_mount ( "cgroup_root" , path , "tmpfs" , MS_NOSUID | MS_NODEV | MS_NOEXEC | MS_RELATIME , "size=10240k,mode=755" , root ) ;
  if ( r < 0 ) {
  SYSERROR ( "could not mount tmpfs to /sys/fs/cgroup in the container" ) ;
  return false ;
  }
  for ( info = base_info ;
```

## [82] reveal_clean_9302_39 | ReadLABELImage (debian) | cat=memory_resource_leak (CWE-401/772)
- **IDs**: `reveal:train:9302` -> `reveal:train:39` | **sim**: 0.9957 | **sig_changed**: False | **old_acc**: False (call_added)
- **Summary**: Replaces draw_info->geometry = AcquireString(geometry) with CloneString(&draw_info->geometry, geometry) so previously allocated geometry strings are freed.
```diff
--- reveal:train:9302
+++ reveal:train:39
@@ -82,11 +82,11 @@
  InheritException ( exception , & image -> exception ) ;
  image = DestroyImageList ( image ) ;
  return ( ( Image * ) NULL ) ;
  }
  ( void ) FormatLocaleString ( geometry , MaxTextExtent , "%+g%+g" , draw_info -> direction == RightToLeftDirection ? image -> columns - metrics . bounds . x2 : 0.0 , draw_info -> gravity == UndefinedGravity ? metrics . ascent : 0.0 ) ;
- draw_info -> geometry = AcquireString ( geometry ) ;
+ ( void ) CloneString ( & draw_info -> geometry , geometry ) ;
  status = AnnotateImage ( image , draw_info ) ;
  if ( image_info -> pointsize == 0.0 ) {
  char pointsize [ MaxTextExtent ] ;
  ( void ) FormatLocaleString ( pointsize , MaxTextExtent , "%.20g" , draw_info -> pointsize ) ;
  ( void ) SetImageProperty ( image , "label:pointsize" , pointsize ) ;
```

## [83] reveal_clean_9490_16476 | dissect_ipmi_trace (debian) | cat=use_after_free_double_free (CWE-416/415)
- **IDs**: `reveal:train:9490` -> `reveal:train:16476` | **sim**: 0.9984 | **sig_changed**: False | **old_acc**: False (call_target_changed)
- **Summary**: Replaces col_set_str with col_add_str when passing packet-scoped val_to_str output so column storage copies the string instead of retaining a dangling pointer.
```diff
--- reveal:train:9490
+++ reveal:train:16476
@@ -8,11 +8,11 @@
  tmp = tvb_get_guint8 ( tvb , 0 ) ;
  block_type = ( tmp >> 4 ) & 3 ;
  chn_num = tmp & 0xF ;
  data_type = tvb_get_guint8 ( tvb , 7 ) ;
  col_add_fstr ( pinfo -> cinfo , COL_DEF_SRC , "Channel %d" , chn_num ) ;
- col_set_str ( pinfo -> cinfo , COL_PROTOCOL , val_to_str ( data_type , str_protocol_types , "Reserved (0x%02x)" ) ) ;
+ col_add_str ( pinfo -> cinfo , COL_PROTOCOL , val_to_str ( data_type , str_protocol_types , "Reserved (0x%02x)" ) ) ;
  col_clear ( pinfo -> cinfo , COL_INFO ) ;
  if ( block_type == HPM2_TRACE_PACKET_DATA ) {
  col_set_str ( pinfo -> cinfo , COL_INFO , "Trace Packet Data" ) ;
  }
  else if ( block_type == HPM2_CHN_STATE_NOTIFY ) {
```

## [84] reveal_clean_9500_16349 | nsv_parse_NSVf_header (debian) | cat=infinite_loop_resource_exhaustion (CWE-835/400)
- **IDs**: `reveal:train:9500` -> `reveal:train:16349` | **sim**: 0.9911 | **sig_changed**: False | **old_acc**: True (error_check)
- **Summary**: Adds avio_feof(pb) check inside the table_entries_used loop in nsv_parse_NSVf_header to abort on truncated input instead of spinning at EOF.
```diff
--- reveal:train:9500
+++ reveal:train:16349
@@ -58,11 +58,14 @@
  if ( ( unsigned ) table_entries_used >= UINT_MAX / sizeof ( uint32_t ) ) return - 1 ;
  nsv -> nsvs_file_offset = av_malloc_array ( ( unsigned ) table_entries_used , sizeof ( uint32_t ) ) ;
  if ( ! nsv -> nsvs_file_offset ) return AVERROR ( ENOMEM ) ;
  for ( i = 0 ;
  i < table_entries_used ;
- i ++ ) nsv -> nsvs_file_offset [ i ] = avio_rl32 ( pb ) + size ;
+ i ++ ) {
+ if ( avio_feof ( pb ) ) return AVERROR_INVALIDDATA ;
+ nsv -> nsvs_file_offset [ i ] = avio_rl32 ( pb ) + size ;
+ }
  if ( table_entries > table_entries_used && avio_rl32 ( pb ) == MKTAG ( 'T' , 'O' , 'C' , '2' ) ) {
  nsv -> nsvs_timestamps = av_malloc_array ( ( unsigned ) table_entries_used , sizeof ( uint32_t ) ) ;
  if ( ! nsv -> nsvs_timestamps ) return AVERROR ( ENOMEM ) ;
  for ( i = 0 ;
  i < table_entries_used ;
```

## [85] reveal_clean_9520_6620 | get_pid_environ_val (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:9520` -> `reveal:train:6620` | **sim**: 0.9237 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Replaces unbounded reads into a 500-byte stack buffer with a dynamically resized malloc/realloc buffer in get_pid_environ_val, preventing stack buffer overflow.
```diff
--- reveal:train:9520
+++ reveal:train:6620
@@ -1,16 +1,21 @@
 static char * get_pid_environ_val ( pid_t pid , char * val ) {
- char temp [ 500 ] ;
+ int temp_size = 500 ;
+ char * temp = malloc ( temp_size ) ;
  int i = 0 ;
  int foundit = 0 ;
  FILE * fp ;
  sprintf ( temp , "/proc/%d/environ" , pid ) ;
  fp = fopen ( temp , "r" ) ;
  if ( fp == NULL ) return NULL ;
  for ( ;
  ;
  ) {
+ if ( i >= temp_size ) {
+ temp_size *= 2 ;
+ temp = realloc ( temp , temp_size ) ;
+ }
  temp [ i ] = fgetc ( fp ) ;
  if ( foundit == 1 && ( temp [ i ] == 0 || temp [ i ] == '\0' || temp [ i ] == EOF ) ) {
  char * ret ;
  temp [ i ] = 0 ;
  ret = malloc ( strlen ( temp ) + 10 ) ;
```

## [86] reveal_clean_9560_6603 | parse_CTableColumn (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:9560` -> `reveal:train:6603` | **sim**: 0.9738 | **sig_changed**: True | **old_acc**: True (boundary_condition)
- **Summary**: Replaces DISSECTOR_ASSERT(type != NULL) on untrusted packet column type with an explicit NULL check and expert warning, preventing remote crash.
```diff
--- reveal:train:9560
+++ reveal:train:6603
@@ -1,6 +1,6 @@
-static int parse_CTableColumn ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CTableColumn * col , const char * fmt , ... ) {
+static int parse_CTableColumn ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CTableColumn * col , const char * fmt , ... ) {
  static const value_string DBAGGTTYPE [ ] = {
  {
  0x0 , "DBAGGTTYPE_BYNONE" }
  , {
  0x1 , "DBAGGTTYPE_SUM" }
@@ -26,11 +26,11 @@
  0xB , "DBAGGTTYPE_EDITDISTANCE" }
  , {
  0 , NULL }
  }
  ;
- proto_item * item ;
+ proto_item * item , * ti_type ;
  proto_tree * tree ;
  va_list ap ;
  struct vtype_data * type ;
  enum vType vtype_val = VT_EMPTY ;
  enum vType vtype_valhi = VT_EMPTY ;
@@ -57,12 +57,15 @@
  else {
  modifier = "|(Unknown, possibly error)" ;
  }
  }
  type = vType_get_type ( vtype_val ) ;
- DISSECTOR_ASSERT ( type != NULL ) ;
- proto_tree_add_string_format_value ( tree , hf_mswsp_ctablecolumn_vtype , tvb , offset , 4 , type -> str , "%s%s" , type -> str , modifier ) ;
+ if ( type == NULL ) {
+ ti_type = proto_tree_add_string ( tree , hf_mswsp_ctablecolumn_vtype , tvb , offset , 4 , "Unknown CTableColumn type" ) ;
+ expert_add_info ( pinfo , ti_type , & ei_mswsp_invalid_variant_type ) ;
+ }
+ else proto_tree_add_string_format_value ( tree , hf_mswsp_ctablecolumn_vtype , tvb , offset , 4 , type -> str , "%s%s" , type -> str , modifier ) ;
  offset += 4 ;
  used = tvb_get_guint8 ( tvb , offset ) ;
  col -> aggregateused = used ;
  proto_tree_add_uint ( tree , hf_mswsp_ctablecolumn_aggused , tvb , offset , 1 , used ) ;
  offset += 1 ;
```

## [87] reveal_clean_9636_1940 | dissect_spoolss_keybuffer (debian) | cat=infinite_loop_resource_exhaustion (CWE-835/400)
- **IDs**: `reveal:train:9636` -> `reveal:train:1940` | **sim**: 0.9762 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Adds offset > 0 to the while loop guard in dissect_spoolss_keybuffer to terminate if offset wraps negative or returns an error, preventing infinite loops.
```diff
--- reveal:train:9636
+++ reveal:train:1940
@@ -5,8 +5,10 @@
  offset = dissect_ndr_uint32 ( tvb , offset , pinfo , tree , di , drep , hf_keybuffer_size , & size ) ;
  end_offset = offset + ( size * 2 ) ;
  if ( end_offset < offset ) {
  end_offset = tvb_reported_length_remaining ( tvb , offset ) + 1 ;
  }
- while ( offset < end_offset ) offset = dissect_spoolss_uint16uni ( tvb , offset , pinfo , tree , drep , NULL , hf_keybuffer ) ;
+ while ( offset > 0 && offset < end_offset ) {
+ offset = dissect_spoolss_uint16uni ( tvb , offset , pinfo , tree , drep , NULL , hf_keybuffer ) ;
+ }
  return offset ;
  }
```
