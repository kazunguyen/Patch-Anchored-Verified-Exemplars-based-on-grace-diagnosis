# Adversarial Audit of Retained High-Confidence Pairs — Part 2/2 (n=87)

## [1] reveal_clean_9683_14691 | img_alloc_helper (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:9683` -> `reveal:train:14691` | **sim**: 0.9519 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Computes alloc_size in uint64_t and validates alloc_size == (size_t)alloc_size before img_buf_memalign, preventing 32-bit allocation overflow.
```diff
--- reveal:train:9683
+++ reveal:train:14691
@@ -53,11 +53,13 @@
  else {
  memset ( img , 0 , sizeof ( vpx_image_t ) ) ;
  }
  img -> img_data = img_data ;
  if ( ! img_data ) {
- img -> img_data = img_buf_memalign ( buf_align , ( ( fmt & VPX_IMG_FMT_PLANAR ) ? h * s * bps / 8 : h * s ) ) ;
+ const uint64_t alloc_size = ( fmt & VPX_IMG_FMT_PLANAR ) ? ( uint64_t ) h * s * bps / 8 : ( uint64_t ) h * s ;
+ if ( alloc_size != ( size_t ) alloc_size ) goto fail ;
+ img -> img_data = img_buf_memalign ( buf_align , ( size_t ) alloc_size ) ;
  img -> img_data_owner = 1 ;
  }
  if ( ! img -> img_data ) goto fail ;
  img -> fmt = fmt ;
  img -> bit_depth = ( fmt & VPX_IMG_FMT_HIGH ) ? 16 : 8 ;
```

## [2] reveal_clean_9729_11237 | av_image_fill_pointers (debian) | cat=off_by_one_boundary (CWE-193)
- **IDs**: `reveal:train:9729` -> `reveal:train:11237` | **sim**: 0.9893 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Reorders loop condition from has_plane[i] && i < 4 to i < 4 && has_plane[i], eliminating an off-by-one out-of-bounds read at has_plane[4].
```diff
--- reveal:train:9729
+++ reveal:train:11237
@@ -16,11 +16,11 @@
  for ( i = 0 ;
  i < 4 ;
  i ++ ) has_plane [ desc -> comp [ i ] . plane ] = 1 ;
  total_size = size [ 0 ] ;
  for ( i = 1 ;
- has_plane [ i ] && i < 4 ;
+ i < 4 && has_plane [ i ] ;
  i ++ ) {
  int h , s = ( i == 1 || i == 2 ) ? desc -> log2_chroma_h : 0 ;
  data [ i ] = data [ i - 1 ] + size [ i - 1 ] ;
  h = ( height + ( 1 << s ) - 1 ) >> s ;
  if ( linesizes [ i ] > INT_MAX / h ) return AVERROR ( EINVAL ) ;
```

## [3] reveal_clean_9788_14509 | vp9_get_frame_buffer (chrome) | cat=uninitialized_memory (CWE-457/908)
- **IDs**: `reveal:train:9788` -> `reveal:train:14509` | **sim**: 0.9623 | **sig_changed**: False | **old_acc**: True (zero_init)
- **Summary**: Zero-initializes the reallocated frame buffer with vpx_memset in vp9_get_frame_buffer to prevent uninitialized heap memory disclosure.
```diff
--- reveal:train:9788
+++ reveal:train:14509
@@ -9,10 +9,11 @@
  }
  if ( i == int_fb_list -> num_internal_frame_buffers ) return - 1 ;
  if ( int_fb_list -> int_fb [ i ] . size < min_size ) {
  int_fb_list -> int_fb [ i ] . data = ( uint8_t * ) vpx_realloc ( int_fb_list -> int_fb [ i ] . data , min_size ) ;
  if ( ! int_fb_list -> int_fb [ i ] . data ) return - 1 ;
+ vpx_memset ( int_fb_list -> int_fb [ i ] . data , 0 , min_size ) ;
  int_fb_list -> int_fb [ i ] . size = min_size ;
  }
  fb -> data = int_fb_list -> int_fb [ i ] . data ;
  fb -> size = int_fb_list -> int_fb [ i ] . size ;
  int_fb_list -> int_fb [ i ] . in_use = 1 ;
```

## [4] reveal_clean_9797_10502 | jas_image_readcmpt (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:9797` -> `reveal:train:10502` | **sim**: 0.9703 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Rejects zero-row or zero-column matrices in jas_image_readcmpt before jas_matrix_getref(data, 0, 0) accesses an empty matrix.
```diff
--- reveal:train:9797
+++ reveal:train:10502
@@ -11,10 +11,13 @@
  if ( cmptno < 0 || cmptno >= image -> numcmpts_ ) {
  return - 1 ;
  }
  cmpt = image -> cmpts_ [ cmptno ] ;
  if ( x >= cmpt -> width_ || y >= cmpt -> height_ || x + width > cmpt -> width_ || y + height > cmpt -> height_ ) {
+ return - 1 ;
+ }
+ if ( ! jas_matrix_numrows ( data ) || ! jas_matrix_numcols ( data ) ) {
  return - 1 ;
  }
  if ( jas_matrix_numrows ( data ) != height || jas_matrix_numcols ( data ) != width ) {
  if ( jas_matrix_resize ( data , height , width ) ) {
  return - 1 ;
```

## [5] reveal_clean_9838_5661 | rfc2047_decode_word (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:9838` -> `reveal:train:5661` | **sim**: 0.9665 | **sig_changed**: False | **old_acc**: False (call_added)
- **Summary**: Passes allocated output buffer length olen to mutt_b64_decode to bound base64 decoding into out.
```diff
--- reveal:train:9838
+++ reveal:train:5661
@@ -21,12 +21,13 @@
  }
  mutt_buffer_addch ( & buf , '\0' ) ;
  return buf . data ;
  }
  else if ( enc == ENCBASE64 ) {
- char * out = mutt_mem_malloc ( 3 * len / 4 + 1 ) ;
- int dlen = mutt_b64_decode ( out , it ) ;
+ const int olen = 3 * len / 4 + 1 ;
+ char * out = mutt_mem_malloc ( olen ) ;
+ int dlen = mutt_b64_decode ( out , it , olen ) ;
  if ( dlen == - 1 ) {
  FREE ( & out ) ;
  return NULL ;
  }
  out [ dlen ] = '\0' ;
```

## [6] reveal_clean_10093_8447 | jbig2_decode_halftone_region (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:10093` -> `reveal:train:8447` | **sim**: 0.9951 | **sig_changed**: False | **old_acc**: True (integer_type)
- **Summary**: Changes 1 << ++HBPP to unsigned 1U << ++HBPP and i to uint32_t to prevent signed shift overflow and signedness mismatch.
```diff
--- reveal:train:10093
+++ reveal:train:8447
@@ -2,11 +2,11 @@
  uint32_t HBPP ;
  uint32_t HNUMPATS ;
  uint8_t * * GI ;
  Jbig2Image * HSKIP = NULL ;
  Jbig2PatternDict * HPATS ;
- int i ;
+ uint32_t i ;
  uint32_t mg , ng ;
  int32_t x , y ;
  uint8_t gray_val ;
  memset ( image -> data , params -> HDEFPIXEL , image -> stride * image -> height ) ;
  if ( params -> HENABLESKIP == 1 ) {
@@ -17,11 +17,11 @@
  jbig2_error ( ctx , JBIG2_SEVERITY_WARNING , segment -> number , "no pattern dictionary found, skipping halftone image" ) ;
  return - 1 ;
  }
  HNUMPATS = HPATS -> n_patterns ;
  HBPP = 0 ;
- while ( HNUMPATS > ( 1 << ++ HBPP ) ) ;
+ while ( HNUMPATS > ( 1U << ++ HBPP ) ) ;
  GI = jbig2_decode_gray_scale_image ( ctx , segment , data , size , params -> HMMR , params -> HGW , params -> HGH , HBPP , params -> HENABLESKIP , HSKIP , params -> HTEMPLATE , GB_stats ) ;
  if ( ! GI ) {
  jbig2_error ( ctx , JBIG2_SEVERITY_WARNING , segment -> number , "unable to acquire gray-scale image, skipping halftone image" ) ;
  return - 1 ;
  }
```

## [7] reveal_clean_10181_10684 | jpc_qmfb_split_colgrp (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:10181` -> `reveal:train:10684` | **sim**: 0.9844 | **sig_changed**: False | **old_acc**: False (argument_changed)
- **Summary**: Replaces jas_alloc2 with jas_alloc3 including JPC_QMFB_COLGRPSIZE so heap buffer size matches loop writes.
```diff
--- reveal:train:10181
+++ reveal:train:10684
@@ -7,19 +7,19 @@
  register jpc_fix_t * srcptr2 ;
  register jpc_fix_t * dstptr2 ;
  register int n ;
  register int i ;
  int m ;
- int hstartcol ;
+ int hstartrow ;
  if ( bufsize > QMFB_SPLITBUFSIZE ) {
- if ( ! ( buf = jas_alloc2 ( bufsize , sizeof ( jpc_fix_t ) ) ) ) {
+ if ( ! ( buf = jas_alloc3 ( bufsize , JPC_QMFB_COLGRPSIZE , sizeof ( jpc_fix_t ) ) ) ) {
  abort ( ) ;
  }
  }
  if ( numrows >= 2 ) {
- hstartcol = ( numrows + 1 - parity ) >> 1 ;
- m = numrows - hstartcol ;
+ hstartrow = ( numrows + 1 - parity ) >> 1 ;
+ m = numrows - hstartrow ;
  n = m ;
  dstptr = buf ;
  srcptr = & a [ ( 1 - parity ) * stride ] ;
  while ( n -- > 0 ) {
  dstptr2 = dstptr ;
@@ -48,11 +48,11 @@
  ++ srcptr2 ;
  }
  dstptr += stride ;
  srcptr += stride << 1 ;
  }
- dstptr = & a [ hstartcol * stride ] ;
+ dstptr = & a [ hstartrow * stride ] ;
  srcptr = buf ;
  n = m ;
  while ( n -- > 0 ) {
  dstptr2 = dstptr ;
  srcptr2 = srcptr ;
```

## [8] reveal_clean_10399_14900 | get_value (debian) | cat=null_pointer_dereference (CWE-476)
- **IDs**: `reveal:train:10399` -> `reveal:train:14900` | **sim**: 0.9959 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Checks if id is NULL before calling Py_INCREF and PyDict_DelItemString during BSON DBRef decoding.
```diff
--- reveal:train:10399
+++ reveal:train:14900
@@ -44,12 +44,18 @@
  PyObject * collection = PyDict_GetItemString ( value , "$ref" ) ;
  PyObject * id = PyDict_GetItemString ( value , "$id" ) ;
  PyObject * database = PyDict_GetItemString ( value , "$db" ) ;
  Py_INCREF ( collection ) ;
  PyDict_DelItemString ( value , "$ref" ) ;
+ if ( id == NULL ) {
+ id = Py_None ;
+ Py_INCREF ( id ) ;
+ }
+ else {
  Py_INCREF ( id ) ;
  PyDict_DelItemString ( value , "$id" ) ;
+ }
  if ( database == NULL ) {
  database = Py_None ;
  Py_INCREF ( database ) ;
  }
  else {
```

## [9] reveal_clean_10638_15116 | status_handler (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:10638` -> `reveal:train:15116` | **sim**: 0.9978 | **sig_changed**: False | **old_acc**: False (code_modified)
- **Summary**: Sets linesize to *alinelen + linelen + 1 matching the realloc size instead of over-incrementing it.
```diff
--- reveal:train:10638
+++ reveal:train:15116
@@ -33,11 +33,11 @@
  if ( uiserver -> colon . attic . linesize < * alinelen + linelen + 1 ) {
  char * newline = realloc ( * aline , * alinelen + linelen + 1 ) ;
  if ( ! newline ) err = gpg_error_from_syserror ( ) ;
  else {
  * aline = newline ;
- uiserver -> colon . attic . linesize += linelen + 1 ;
+ uiserver -> colon . attic . linesize = * alinelen + linelen + 1 ;
  }
  }
  if ( ! err ) {
  dst = * aline + * alinelen ;
  while ( ! err && src < end ) {
```

## [10] reveal_clean_10655_4767 | dump_routines_for_db (debian) | cat=format_string_or_injection (CWE-134/78/89)
- **IDs**: `reveal:train:10655` -> `reveal:train:4767` | **sim**: 0.998 | **sig_changed**: False | **old_acc**: False (call_added)
- **Summary**: Wraps database name in fix_for_comment when emitting SQL comments to prevent comment-breakout SQL injection.
```diff
--- reveal:train:10655
+++ reveal:train:4767
@@ -12,11 +12,11 @@
  char db_cl_name [ MY_CS_NAME_SIZE ] ;
  int db_cl_altered = FALSE ;
  DBUG_ENTER ( "dump_routines_for_db" ) ;
  DBUG_PRINT ( "enter" , ( "db: '%s'" , db ) ) ;
  mysql_real_escape_string ( mysql , db_name_buff , db , ( ulong ) strlen ( db ) ) ;
- print_comment ( sql_file , 0 , "\n--\n-- Dumping routines for database '%s'\n--\n" , db ) ;
+ print_comment ( sql_file , 0 , "\n--\n-- Dumping routines for database '%s'\n--\n" , fix_for_comment ( db ) ) ;
  if ( lock_tables ) mysql_query ( mysql , "LOCK TABLES mysql.proc READ" ) ;
  if ( fetch_db_collation ( db , db_cl_name , sizeof ( db_cl_name ) ) ) DBUG_RETURN ( 1 ) ;
  if ( switch_character_set_results ( mysql , "binary" ) ) DBUG_RETURN ( 1 ) ;
  if ( opt_xml ) fputs ( "\t<routines>\n" , sql_file ) ;
  for ( i = 0 ;
```

## [11] reveal_clean_10713_16760 | evbuffer_add (chrome) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:10713` -> `reveal:train:16760` | **sim**: 0.9672 | **sig_changed**: False | **old_acc**: False (rename)
- **Summary**: Checks buf->totallen - used < datlen instead of summing used + datlen to prevent integer overflow before memcpy.
```diff
--- reveal:train:10713
+++ reveal:train:16760
@@ -1,9 +1,9 @@
 int evbuffer_add ( struct evbuffer * buf , const void * data , size_t datlen ) {
- size_t need = buf -> misalign + buf -> off + datlen ;
+ size_t used = buf -> misalign + buf -> off ;
  size_t oldoff = buf -> off ;
- if ( buf -> totallen < need ) {
+ if ( buf -> totallen - used < datlen ) {
  if ( evbuffer_expand ( buf , datlen ) == - 1 ) return ( - 1 ) ;
  }
  memcpy ( buf -> buffer + buf -> off , data , datlen ) ;
  buf -> off += datlen ;
  if ( datlen && buf -> cb != NULL ) ( * buf -> cb ) ( buf , oldoff , buf -> off , buf -> cbarg ) ;
```

## [12] reveal_clean_10796_5732 | c2i_ASN1_BIT_STRING (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:10796` -> `reveal:train:5732` | **sim**: 0.9701 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Rejects ASN.1 bit-string padding counts i > 7 before shifting 0xff << i and storing flags.
```diff
--- reveal:train:10796
+++ reveal:train:5732
@@ -11,12 +11,16 @@
  if ( ( ret = M_ASN1_BIT_STRING_new ( ) ) == NULL ) return ( NULL ) ;
  }
  else ret = ( * a ) ;
  p = * pp ;
  i = * ( p ++ ) ;
+ if ( i > 7 ) {
+ i = ASN1_R_INVALID_BIT_STRING_BITS_LEFT ;
+ goto err ;
+ }
  ret -> flags &= ~ ( ASN1_STRING_FLAG_BITS_LEFT | 0x07 ) ;
- ret -> flags |= ( ASN1_STRING_FLAG_BITS_LEFT | ( i & 0x07 ) ) ;
+ ret -> flags |= ( ASN1_STRING_FLAG_BITS_LEFT | i ) ;
  if ( len -- > 1 ) {
  s = ( unsigned char * ) OPENSSL_malloc ( ( int ) len ) ;
  if ( s == NULL ) {
  i = ERR_R_MALLOC_FAILURE ;
  goto err ;
```

## [13] reveal_clean_10817_1373 | dump_table (debian) | cat=format_string_or_injection (CWE-134/78/89)
- **IDs**: `reveal:train:10817` -> `reveal:train:1373` | **sim**: 0.9978 | **sig_changed**: False | **old_acc**: False (call_added)
- **Summary**: Sanitizes table, where, and order_by strings with fix_for_comment in print_comment to prevent SQL comment injection.
```diff
--- reveal:train:10817
+++ reveal:train:1373
@@ -68,20 +68,20 @@
  dynstr_free ( & query_string ) ;
  DBUG_VOID_RETURN ;
  }
  }
  else {
- print_comment ( md_result_file , 0 , "\n--\n-- Dumping data for table %s\n--\n" , result_table ) ;
+ print_comment ( md_result_file , 0 , "\n--\n-- Dumping data for table %s\n--\n" , fix_for_comment ( result_table ) ) ;
  dynstr_append_checked ( & query_string , "SELECT /*!40001 SQL_NO_CACHE */ * FROM " ) ;
  dynstr_append_checked ( & query_string , result_table ) ;
  if ( where ) {
- print_comment ( md_result_file , 0 , "-- WHERE: %s\n" , where ) ;
+ print_comment ( md_result_file , 0 , "-- WHERE: %s\n" , fix_for_comment ( where ) ) ;
  dynstr_append_checked ( & query_string , " WHERE " ) ;
  dynstr_append_checked ( & query_string , where ) ;
  }
  if ( order_by ) {
- print_comment ( md_result_file , 0 , "-- ORDER BY: %s\n" , order_by ) ;
+ print_comment ( md_result_file , 0 , "-- ORDER BY: %s\n" , fix_for_comment ( order_by ) ) ;
  dynstr_append_checked ( & query_string , " ORDER BY " ) ;
  dynstr_append_checked ( & query_string , order_by ) ;
  }
  if ( ! opt_xml && ! opt_compact ) {
  fputs ( "\n" , md_result_file ) ;
```

## [14] reveal_clean_10903_11111 | BIO_vprintf (debian) | cat=error_return_check (CWE-252/703)
- **IDs**: `reveal:train:10903` -> `reveal:train:11111` | **sim**: 0.951 | **sig_changed**: False | **old_acc**: True (resource_release)
- **Summary**: Checks _dopr return status and frees dynbuf on failure instead of proceeding to BIO_write.
```diff
--- reveal:train:10903
+++ reveal:train:11111
@@ -6,11 +6,14 @@
  size_t hugebufsize = sizeof ( hugebuf ) ;
  char * dynbuf = NULL ;
  int ignored ;
  dynbuf = NULL ;
  CRYPTO_push_info ( "doapr()" ) ;
- _dopr ( & hugebufp , & dynbuf , & hugebufsize , & retlen , & ignored , format , args ) ;
+ if ( ! _dopr ( & hugebufp , & dynbuf , & hugebufsize , & retlen , & ignored , format , args ) ) {
+ OPENSSL_free ( dynbuf ) ;
+ return - 1 ;
+ }
  if ( dynbuf ) {
  ret = BIO_write ( bio , dynbuf , ( int ) retlen ) ;
  OPENSSL_free ( dynbuf ) ;
  }
  else {
```

## [15] reveal_clean_11050_12807 | Curl_auth_create_plain_message (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:11050` -> `reveal:train:12807` | **sim**: 0.9949 | **sig_changed**: False | **old_acc**: True (constant_changed)
- **Summary**: Tightens ulen > SIZE_T_MAX / 4 check so 2 * ulen + plen + 2 cannot overflow size_t before malloc.
```diff
--- reveal:train:11050
+++ reveal:train:12807
@@ -6,11 +6,11 @@
  size_t plainlen ;
  * outlen = 0 ;
  * outptr = NULL ;
  ulen = strlen ( userp ) ;
  plen = strlen ( passwdp ) ;
- if ( ( ulen > SIZE_T_MAX / 2 ) || ( plen > ( SIZE_T_MAX / 2 - 2 ) ) ) return CURLE_OUT_OF_MEMORY ;
+ if ( ( ulen > SIZE_T_MAX / 4 ) || ( plen > ( SIZE_T_MAX / 2 - 2 ) ) ) return CURLE_OUT_OF_MEMORY ;
  plainlen = 2 * ulen + plen + 2 ;
  plainauth = malloc ( plainlen ) ;
  if ( ! plainauth ) return CURLE_OUT_OF_MEMORY ;
  memcpy ( plainauth , userp , ulen ) ;
  plainauth [ ulen ] = '\0' ;
```

## [16] reveal_clean_11067_4288 | read_gif (debian) | cat=use_after_free_double_free (CWE-416/415)
- **IDs**: `reveal:train:11067` -> `reveal:train:4288` | **sim**: 0.997 | **sig_changed**: False | **old_acc**: False (statement_added)
- **Summary**: Clears gfi = 0 after Gif_RemoveImage before jumping to done cleanup to prevent double-free/use-after-free.
```diff
--- reveal:train:11067
+++ reveal:train:4288
@@ -28,10 +28,11 @@
  gfi -> identifier = last_name ;
  last_name = 0 ;
  if ( ! Gif_AddImage ( gfs , gfi ) ) goto done ;
  else if ( ! read_image ( grr , & gfc , gfi , read_flags ) ) {
  Gif_RemoveImage ( gfs , gfs -> nimages - 1 ) ;
+ gfi = 0 ;
  goto done ;
  }
  gfc . gfi = gfi = Gif_NewImage ( ) ;
  if ( ! gfi ) goto done ;
  break ;
```

## [17] reveal_clean_11223_11896 | _evsignal_set_handler (chrome) | cat=use_after_free_double_free (CWE-416/415)
- **IDs**: `reveal:train:11223` -> `reveal:train:11896` | **sim**: 0.9749 | **sig_changed**: False | **old_acc**: False (statement_added)
- **Summary**: Resets sig->sh_old[evsignal] to NULL after free on sigaction/signal failure to prevent dangling pointer reuse.
```diff
--- reveal:train:11223
+++ reveal:train:11896
@@ -25,15 +25,17 @@
  sa . sa_flags |= SA_RESTART ;
  sigfillset ( & sa . sa_mask ) ;
  if ( sigaction ( evsignal , & sa , sig -> sh_old [ evsignal ] ) == - 1 ) {
  event_warn ( "sigaction" ) ;
  free ( sig -> sh_old [ evsignal ] ) ;
+ sig -> sh_old [ evsignal ] = NULL ;
  return ( - 1 ) ;
  }
  # else if ( ( sh = signal ( evsignal , handler ) ) == SIG_ERR ) {
  event_warn ( "signal" ) ;
  free ( sig -> sh_old [ evsignal ] ) ;
+ sig -> sh_old [ evsignal ] = NULL ;
  return ( - 1 ) ;
  }
  * sig -> sh_old [ evsignal ] = sh ;
  # endif return ( 0 ) ;
  }
```

## [18] reveal_clean_11293_7623 | resolv_conf_parse_line (chrome) | cat=null_pointer_dereference (CWE-476)
- **IDs**: `reveal:train:11293` -> `reveal:train:7623` | **sim**: 0.9961 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Checks nameserver != NULL before calling inet_aton when parsing resolv.conf lines.
```diff
--- reveal:train:11293
+++ reveal:train:7623
@@ -4,11 +4,11 @@
  # define NEXT_TOKEN strtok_r ( NULL , delims , & strtok_state ) char * const first_token = strtok_r ( start , delims , & strtok_state ) ;
  if ( ! first_token ) return ;
  if ( ! strcmp ( first_token , "nameserver" ) && ( flags & DNS_OPTION_NAMESERVERS ) ) {
  const char * const nameserver = NEXT_TOKEN ;
  struct in_addr ina ;
- if ( inet_aton ( nameserver , & ina ) ) {
+ if ( nameserver && inet_aton ( nameserver , & ina ) ) {
  evdns_nameserver_add ( ina . s_addr ) ;
  }
  }
  else if ( ! strcmp ( first_token , "domain" ) && ( flags & DNS_OPTION_SEARCH ) ) {
  const char * const domain = NEXT_TOKEN ;
```

## [19] reveal_clean_11328_12269 | dissct_rsl_ipaccess_msg (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:11328` -> `reveal:train:12269` | **sim**: 0.9959 | **sig_changed**: False | **old_acc**: False (statement_removed)
- **Summary**: Returns reported length instead of calling DISSECTOR_ASSERT_NOT_REACHED on unknown TLV types.
```diff
--- reveal:train:11328
+++ reveal:train:12269
@@ -27,12 +27,11 @@
  len = tvb_get_guint8 ( tvb , offset + 1 ) ;
  break ;
  case TLV_TYPE_TL16V : hlen = 3 ;
  len = tvb_get_guint8 ( tvb , offset + 1 ) << 8 | tvb_get_guint8 ( tvb , offset + 2 ) ;
  break ;
- case TLV_TYPE_UNKNOWN : default : DISSECTOR_ASSERT_NOT_REACHED ( ) ;
- break ;
+ case TLV_TYPE_UNKNOWN : default : return tvb_reported_length ( tvb ) ;
  }
  ti = proto_tree_add_item ( tree , hf_rsl_ie_id , tvb , offset , 1 , ENC_BIG_ENDIAN ) ;
  ie_tree = proto_item_add_subtree ( ti , ett_ie_local_port ) ;
  offset += hlen ;
  switch ( tag ) {
```

## [20] reveal_clean_11355_15850 | calc_arraycontsel (debian) | cat=auth_access_or_path_validation (CWE-22/285/862)
- **IDs**: `reveal:train:11355` -> `reveal:train:15850` | **sim**: 0.987 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Adds statistic_proc_security_check before accessing column statistics with cmpfunc.
```diff
--- reveal:train:11355
+++ reveal:train:15850
@@ -5,11 +5,11 @@
  ArrayType * array ;
  typentry = lookup_type_cache ( elemtype , TYPECACHE_CMP_PROC_FINFO ) ;
  if ( ! OidIsValid ( typentry -> cmp_proc_finfo . fn_oid ) ) return DEFAULT_SEL ( operator ) ;
  cmpfunc = & typentry -> cmp_proc_finfo ;
  array = DatumGetArrayTypeP ( constval ) ;
- if ( HeapTupleIsValid ( vardata -> statsTuple ) ) {
+ if ( HeapTupleIsValid ( vardata -> statsTuple ) && statistic_proc_security_check ( vardata , cmpfunc -> fn_oid ) ) {
  Form_pg_statistic stats ;
  Datum * values ;
  int nvalues ;
  float4 * numbers ;
  int nnumbers ;
```

## [21] reveal_clean_11376_12451 | set_indic_properties (chrome) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:11376` -> `reveal:train:12451` | **sim**: 0.9956 | **sig_changed**: False | **old_acc**: False (call_target_changed)
- **Summary**: Replaces FLAG(cat) with FLAG_SAFE(cat) to prevent out-of-range bit-shift undefined behavior when cat >= 32.
```diff
--- reveal:train:11376
+++ reveal:train:12451
@@ -24,18 +24,18 @@
  else if ( unlikely ( u == 0xA9BEu ) ) cat = OT_CM2 ;
  else if ( unlikely ( u == 0xA9BDu ) ) {
  cat = OT_M ;
  pos = POS_POST_C ;
  }
- if ( ( FLAG ( cat ) & CONSONANT_FLAGS ) ) {
+ if ( ( FLAG_SAFE ( cat ) & CONSONANT_FLAGS ) ) {
  pos = POS_BASE_C ;
  if ( is_ra ( u ) ) cat = OT_Ra ;
  }
  else if ( cat == OT_M ) {
  pos = matra_position ( u , pos ) ;
  }
- else if ( ( FLAG ( cat ) & ( FLAG ( OT_SM ) | FLAG ( OT_VD ) | FLAG ( OT_A ) | FLAG ( OT_Symbol ) ) ) ) {
+ else if ( ( FLAG_SAFE ( cat ) & ( FLAG ( OT_SM ) | FLAG ( OT_VD ) | FLAG ( OT_A ) | FLAG ( OT_Symbol ) ) ) ) {
  pos = POS_SMVD ;
  }
  if ( unlikely ( u == 0x0B01u ) ) pos = POS_BEFORE_SUB ;
  info . indic_category ( ) = cat ;
  info . indic_position ( ) = pos ;
```

## [22] reveal_clean_11425_6605 | pimv1_print (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:11425` -> `reveal:train:6605` | **sim**: 0.9938 | **sig_changed**: False | **old_acc**: False (call_added)
- **Summary**: Adds ND_TCHECK(bp[4]) bounds check before reading bp[4].
```diff
--- reveal:train:11425
+++ reveal:train:6605
@@ -47,10 +47,11 @@
  ND_PRINT ( ( ndo , " %s pref %d metric %d" , ( bp [ 20 ] & 0x80 ) ? "RP-tree" : "SPT" , EXTRACT_32BITS ( & bp [ 20 ] ) & 0x7fffffff , EXTRACT_32BITS ( & bp [ 24 ] ) ) ) ;
  break ;
  case PIMV1_TYPE_JOIN_PRUNE : case PIMV1_TYPE_GRAFT : case PIMV1_TYPE_GRAFT_ACK : if ( ndo -> ndo_vflag ) pimv1_join_prune_print ( ndo , & bp [ 8 ] , len - 8 ) ;
  break ;
  }
+ ND_TCHECK ( bp [ 4 ] ) ;
  if ( ( bp [ 4 ] >> 4 ) != 1 ) ND_PRINT ( ( ndo , " [v%d]" , bp [ 4 ] >> 4 ) ) ;
  return ;
  trunc : ND_PRINT ( ( ndo , "[|pim]" ) ) ;
  return ;
  }
```

## [23] reveal_clean_11541_12800 | h264_frame_start (chrome) | cat=use_after_free_double_free (CWE-416/415)
- **IDs**: `reveal:train:11541` -> `reveal:train:12800` | **sim**: 0.9894 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Clears h->er.cur_pic to NULL after unref_picture so an early return from ref_picture does not leave a dangling pointer.
```diff
--- reveal:train:11541
+++ reveal:train:12800
@@ -25,10 +25,13 @@
  pic -> recovered = 0 ;
  if ( ( ret = alloc_picture ( h , pic ) ) < 0 ) return ret ;
  if ( ! h -> frame_recovered && ! h -> avctx -> hwaccel && ! ( h -> avctx -> codec -> capabilities & CODEC_CAP_HWACCEL_VDPAU ) ) avpriv_color_frame ( & pic -> f , c ) ;
  h -> cur_pic_ptr = pic ;
  unref_picture ( h , & h -> cur_pic ) ;
+ if ( CONFIG_ERROR_RESILIENCE ) {
+ h -> er . cur_pic = NULL ;
+ }
  if ( ( ret = ref_picture ( h , & h -> cur_pic , h -> cur_pic_ptr ) ) < 0 ) return ret ;
  if ( CONFIG_ERROR_RESILIENCE ) {
  ff_er_frame_start ( & h -> er ) ;
  h -> er . last_pic = h -> er . next_pic = NULL ;
  }
```

## [24] reveal_clean_11577_10801 | e1000e_write_packet_to_guest (debian) | cat=infinite_loop_resource_exhaustion (CWE-835/400)
- **IDs**: `reveal:train:11577` -> `reveal:train:10801` | **sim**: 0.9885 | **sig_changed**: False | **old_acc**: True (condition_added)
- **Summary**: Checks e1000e_ring_empty inside the RX descriptor loop to prevent infinite looping on an empty ring.
```diff
--- reveal:train:11577
+++ reveal:train:10801
@@ -22,10 +22,13 @@
  ;
  bool is_last = false ;
  desc_size = total_size - desc_offset ;
  if ( desc_size > core -> rx_desc_buf_size ) {
  desc_size = core -> rx_desc_buf_size ;
+ }
+ if ( e1000e_ring_empty ( core , rxi ) ) {
+ return ;
  }
  base = e1000e_ring_head_descr ( core , rxi ) ;
  pci_dma_read ( d , base , & desc , core -> rx_desc_len ) ;
  trace_e1000e_rx_descr ( rxi -> idx , base , core -> rx_desc_len ) ;
  e1000e_read_rx_descr ( core , desc , & ba ) ;
```

## [25] reveal_clean_11776_11940 | get_table_structure (debian) | cat=format_string_or_injection (CWE-134/78/89)
- **IDs**: `reveal:train:11776` -> `reveal:train:11940` | **sim**: 0.9981 | **sig_changed**: False | **old_acc**: False (call_added)
- **Summary**: Sanitizes result_table with fix_for_comment in print_comment calls to prevent SQL comment injection.
```diff
--- reveal:train:11776
+++ reveal:train:11940
@@ -43,12 +43,12 @@
  if ( switch_character_set_results ( mysql , "binary" ) || mysql_query_with_error_report ( mysql , & result , buff ) || switch_character_set_results ( mysql , default_charset ) ) DBUG_RETURN ( 0 ) ;
  if ( path ) {
  if ( ! ( sql_file = open_sql_file_for_table ( table , O_WRONLY ) ) ) DBUG_RETURN ( 0 ) ;
  write_header ( sql_file , db ) ;
  }
- if ( strcmp ( table_type , "VIEW" ) == 0 ) print_comment ( sql_file , 0 , "\n--\n-- Temporary table structure for view %s\n--\n\n" , result_table ) ;
- else print_comment ( sql_file , 0 , "\n--\n-- Table structure for table %s\n--\n\n" , result_table ) ;
+ if ( strcmp ( table_type , "VIEW" ) == 0 ) print_comment ( sql_file , 0 , "\n--\n-- Temporary table structure for view %s\n--\n\n" , fix_for_comment ( result_table ) ) ;
+ else print_comment ( sql_file , 0 , "\n--\n-- Table structure for table %s\n--\n\n" , fix_for_comment ( result_table ) ) ;
  if ( opt_drop ) {
  if ( ! general_log_or_slow_log_tables ( db , table ) ) fprintf ( sql_file , "DROP TABLE IF EXISTS %s;
 \n" , opt_quoted_table ) ;
  check_io ( sql_file ) ;
  }
@@ -148,11 +148,11 @@
  if ( ! opt_no_create_info ) {
  if ( path ) {
  if ( ! ( sql_file = open_sql_file_for_table ( table , O_WRONLY ) ) ) DBUG_RETURN ( 0 ) ;
  write_header ( sql_file , db ) ;
  }
- print_comment ( sql_file , 0 , "\n--\n-- Table structure for table %s\n--\n\n" , result_table ) ;
+ print_comment ( sql_file , 0 , "\n--\n-- Table structure for table %s\n--\n\n" , fix_for_comment ( result_table ) ) ;
  if ( opt_drop ) fprintf ( sql_file , "DROP TABLE IF EXISTS %s;
 \n" , result_table ) ;
  if ( ! opt_xml ) fprintf ( sql_file , "CREATE TABLE %s (\n" , result_table ) ;
  else print_xml_tag ( sql_file , "\t" , "\n" , "table_structure" , "name=" , table , NullS ) ;
  check_io ( sql_file ) ;
```

## [26] reveal_clean_11928_4923 | dissect_diameter_base_framed_ipv6_prefix (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:11928` -> `reveal:train:4923` | **sim**: 0.9453 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Checks prefix_len > 128 and restricts the else branch to prefix_len_bytes < 16 before writing into value.bytes.
```diff
--- reveal:train:11928
+++ reveal:train:4923
@@ -1,18 +1,22 @@
 static int dissect_diameter_base_framed_ipv6_prefix ( tvbuff_t * tvb , packet_info * pinfo _U_ , proto_tree * tree , void * data ) {
  diam_sub_dis_t * diam_sub_dis = ( diam_sub_dis_t * ) data ;
  guint8 prefix_len , prefix_len_bytes ;
+ proto_item * pi ;
  proto_tree_add_item ( tree , hf_framed_ipv6_prefix_reserved , tvb , 0 , 1 , ENC_BIG_ENDIAN ) ;
- proto_tree_add_item ( tree , hf_framed_ipv6_prefix_length , tvb , 1 , 1 , ENC_BIG_ENDIAN ) ;
+ pi = proto_tree_add_item ( tree , hf_framed_ipv6_prefix_length , tvb , 1 , 1 , ENC_BIG_ENDIAN ) ;
  prefix_len = tvb_get_guint8 ( tvb , 1 ) ;
+ if ( prefix_len > 128 ) {
+ expert_add_info ( pinfo , pi , & ei_diameter_invalid_ipv6_prefix_len ) ;
+ }
  prefix_len_bytes = prefix_len / 8 ;
  if ( prefix_len % 8 ) prefix_len_bytes ++ ;
  proto_tree_add_item ( tree , hf_framed_ipv6_prefix_bytes , tvb , 2 , prefix_len_bytes , ENC_NA ) ;
  if ( prefix_len_bytes == 16 ) {
  proto_tree_add_item ( tree , hf_framed_ipv6_prefix_ipv6 , tvb , 2 , prefix_len_bytes , ENC_NA ) ;
  }
- else {
+ else if ( prefix_len_bytes < 16 ) {
  struct e_in6_addr value ;
  address addr ;
  memset ( & value . bytes , 0 , sizeof ( value ) ) ;
  tvb_memcpy ( tvb , ( guint8 * ) & value . bytes , 2 , prefix_len_bytes ) ;
  value . bytes [ prefix_len_bytes ] = value . bytes [ prefix_len_bytes ] & ( 0xff << ( prefix_len % 8 ) ) ;
```

## [27] reveal_clean_12071_16413 | handle__publish (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:12071` -> `reveal:train:16413` | **sim**: 0.9815 | **sig_changed**: False | **old_acc**: False (bounds_check)
- **Summary**: Validates UTF-8 over full wire length slen immediately after reading topic, before bridge remapping.
```diff
--- reveal:train:12071
+++ reveal:train:16413
@@ -23,10 +23,14 @@
  return 1 ;
  }
  retain = ( header & 0x01 ) ;
  if ( packet__read_string ( & context -> in_packet , & topic , & slen ) ) return 1 ;
  if ( ! slen ) {
+ mosquitto__free ( topic ) ;
+ return 1 ;
+ }
+ if ( mosquitto_validate_utf8 ( topic , slen ) != MOSQ_ERR_SUCCESS ) {
  mosquitto__free ( topic ) ;
  return 1 ;
  }
  # ifdef WITH_BRIDGE if ( context -> bridge && context -> bridge -> topics && context -> bridge -> topic_remapping ) {
  for ( i = 0 ;
@@ -67,14 +71,10 @@
  }
  }
  }
  }
  # endif if ( mosquitto_pub_topic_check ( topic ) != MOSQ_ERR_SUCCESS ) {
- mosquitto__free ( topic ) ;
- return 1 ;
- }
- if ( mosquitto_validate_utf8 ( topic , strlen ( topic ) ) != MOSQ_ERR_SUCCESS ) {
  mosquitto__free ( topic ) ;
  return 1 ;
  }
  if ( qos > 0 ) {
  if ( packet__read_uint16 ( & context -> in_packet , & mid ) ) {
```

## [28] reveal_clean_12216_16340 | parse_content_type (debian) | cat=memory_resource_leak (CWE-401/772)
- **IDs**: `reveal:train:12216` -> `reveal:train:16340` | **sim**: 0.9697 | **sig_changed**: False | **old_acc**: False (call_added)
- **Summary**: Adds rfc822_parser_deinit(&parser) before returning to release allocated parser resources.
```diff
--- reveal:train:12216
+++ reveal:train:16340
@@ -4,6 +4,7 @@
  rfc822_parser_init ( & parser , hdr -> full_value , hdr -> full_value_len , NULL ) ;
  rfc822_skip_lwsp ( & parser ) ;
  content_type = t_str_new ( 64 ) ;
  ( void ) rfc822_parse_content_type ( & parser , content_type ) ;
  ctx -> content_type_text = strncasecmp ( str_c ( content_type ) , "text/" , 5 ) == 0 || strncasecmp ( str_c ( content_type ) , "message/" , 8 ) == 0 ;
+ rfc822_parser_deinit ( & parser ) ;
  }
```

## [29] reveal_clean_12369_7785 | prc_destroy (debian) | cat=use_after_free_double_free (CWE-416/415)
- **IDs**: `reveal:train:12369` -> `reveal:train:7785` | **sim**: 0.8913 | **sig_changed**: False | **old_acc**: False (statement_added)
- **Summary**: Nullifies prc->cblks, prc->incltree, prc->nlibtree, prc->savincltree, and prc->savnlibtree immediately after freeing/destroying them in prc_destroy(), preventing dangling pointers and double-free/use-after-free.
```diff
--- reveal:train:12369
+++ reveal:train:7785
@@ -6,19 +6,24 @@
  cblkno < prc -> numcblks ;
  ++ cblkno , ++ cblk ) {
  cblk_destroy ( cblk ) ;
  }
  jas_free ( prc -> cblks ) ;
+ prc -> cblks = NULL ;
  }
  if ( prc -> incltree ) {
  jpc_tagtree_destroy ( prc -> incltree ) ;
+ prc -> incltree = NULL ;
  }
  if ( prc -> nlibtree ) {
  jpc_tagtree_destroy ( prc -> nlibtree ) ;
+ prc -> nlibtree = NULL ;
  }
  if ( prc -> savincltree ) {
  jpc_tagtree_destroy ( prc -> savincltree ) ;
+ prc -> savincltree = NULL ;
  }
  if ( prc -> savnlibtree ) {
  jpc_tagtree_destroy ( prc -> savnlibtree ) ;
+ prc -> savnlibtree = NULL ;
  }
  }
```

## [30] reveal_clean_12372_3702 | krb5_encode_krbsecretkey (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:12372` -> `reveal:train:3702` | **sim**: 0.9897 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Fixes currkvno update from key_data[i].key_data_kvno to key_data[i+1].key_data_kvno guarded by if (i < n_key_data - 1), preventing both out-of-bounds read on key_data[i+1] and heap buffer overflow of ret[j] past num_versions+1.
```diff
--- reveal:train:12372
+++ reveal:train:3702
@@ -39,11 +39,11 @@
  ret [ j ] -> bv_len = code -> length ;
  ret [ j ] -> bv_val = code -> data ;
  free ( code ) ;
  j ++ ;
  last = i + 1 ;
- currkvno = key_data [ i ] . key_data_kvno ;
+ if ( i < n_key_data - 1 ) currkvno = key_data [ i + 1 ] . key_data_kvno ;
  }
  }
  ret [ num_versions ] = NULL ;
  cleanup : free ( key_data ) ;
  if ( err != 0 ) {
```

## [31] reveal_clean_12393_1996 | _connectDB (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:12393` -> `reveal:train:1996` | **sim**: 0.965 | **sig_changed**: False | **old_acc**: False (call_added)
- **Summary**: Constructs an escaped 'dbname=' connection string entry via appendConnStrVal(&connstr, newdb) instead of passing raw newdb to PQconnectdbParams(), preventing connection-string parameter injection.
```diff
--- reveal:train:12393
+++ reveal:train:1996
@@ -1,6 +1,7 @@
 static PGconn * _connectDB ( ArchiveHandle * AH , const char * reqdb , const char * requser ) {
+ PQExpBufferData connstr ;
  PGconn * newConn ;
  const char * newdb ;
  const char * newuser ;
  char * password ;
  bool new_pass ;
@@ -12,10 +13,13 @@
  password = AH -> savedPassword ? pg_strdup ( AH -> savedPassword ) : NULL ;
  if ( AH -> promptPassword == TRI_YES && password == NULL ) {
  password = simple_prompt ( "Password: " , 100 , false ) ;
  if ( password == NULL ) exit_horribly ( modulename , "out of memory\n" ) ;
  }
+ initPQExpBuffer ( & connstr ) ;
+ appendPQExpBuffer ( & connstr , "dbname=" ) ;
+ appendConnStrVal ( & connstr , newdb ) ;
  do {
  const char * keywords [ 7 ] ;
  const char * values [ 7 ] ;
  keywords [ 0 ] = "host" ;
  values [ 0 ] = PQhost ( AH -> connection ) ;
@@ -24,11 +28,11 @@
  keywords [ 2 ] = "user" ;
  values [ 2 ] = newuser ;
  keywords [ 3 ] = "password" ;
  values [ 3 ] = password ;
  keywords [ 4 ] = "dbname" ;
- values [ 4 ] = newdb ;
+ values [ 4 ] = connstr . data ;
  keywords [ 5 ] = "fallback_application_name" ;
  values [ 5 ] = progname ;
  keywords [ 6 ] = NULL ;
  values [ 6 ] = NULL ;
  new_pass = false ;
@@ -50,9 +54,10 @@
  if ( PQconnectionUsedPassword ( newConn ) ) {
  if ( AH -> savedPassword ) free ( AH -> savedPassword ) ;
  AH -> savedPassword = pg_strdup ( PQpass ( newConn ) ) ;
  }
  if ( password ) free ( password ) ;
+ termPQExpBuffer ( & connstr ) ;
  _check_database_version ( AH ) ;
  PQsetNoticeProcessor ( newConn , notice_processor , NULL ) ;
  return newConn ;
  }
```

## [32] reveal_clean_12426_1963 | dissect_adb (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:12426` -> `reveal:train:1963` | **sim**: 0.9657 | **sig_changed**: False | **old_acc**: False (bounds_check)
- **Summary**: Clamps chunklen = tvb_captured_length_remaining(tvb, offset) to command_data->data_length - command_data->reassemble_data_length before tvb_memcpy(), preventing heap buffer overflow in command_data->reassemble_data.
```diff
--- reveal:train:12426
+++ reveal:train:1963
@@ -224,16 +224,24 @@
  PROTO_ITEM_SET_GENERATED ( sub_item ) ;
  }
  if ( tvb_captured_length_remaining ( tvb , offset ) > 0 && ( ! is_command || data_length > 0 ) ) {
  guint32 crc = 0 ;
  guint32 i_offset ;
+ if ( ! pinfo -> fd -> flags . visited && command_data && command_data -> reassemble_data_length < command_data -> data_length ) {
+ guint chunklen = tvb_captured_length_remaining ( tvb , offset ) ;
+ if ( chunklen > command_data -> data_length - command_data -> reassemble_data_length ) {
+ chunklen = command_data -> data_length - command_data -> reassemble_data_length ;
+ command_data -> reassemble_error_in_frame = frame_number ;
+ }
+ tvb_memcpy ( tvb , command_data -> reassemble_data + command_data -> reassemble_data_length , offset , chunklen ) ;
+ command_data -> reassemble_data_length += chunklen ;
+ if ( command_data -> reassemble_data_length >= command_data -> data_length ) command_data -> completed_in_frame = frame_number ;
+ }
+ if ( frame_number == command_data -> reassemble_error_in_frame ) {
+ proto_tree_add_expert ( main_tree , pinfo , & ei_invalid_data , tvb , offset , - 1 ) ;
+ }
  if ( ( ! pinfo -> fd -> flags . visited && command_data && command_data -> reassemble_data_length < command_data -> data_length ) || data_length > ( guint32 ) tvb_captured_length_remaining ( tvb , offset ) ) {
- if ( ! pinfo -> fd -> flags . visited && command_data && command_data -> reassemble_data_length < command_data -> data_length ) {
- tvb_memcpy ( tvb , command_data -> reassemble_data + command_data -> reassemble_data_length , offset , tvb_captured_length_remaining ( tvb , offset ) ) ;
- command_data -> reassemble_data_length += tvb_captured_length_remaining ( tvb , offset ) ;
- if ( command_data -> reassemble_data_length >= command_data -> data_length ) command_data -> completed_in_frame = frame_number ;
- }
  proto_tree_add_item ( main_tree , hf_data_fragment , tvb , offset , - 1 , ENC_NA ) ;
  col_append_str ( pinfo -> cinfo , COL_INFO , "Data Fragment" ) ;
  offset = tvb_captured_length ( tvb ) ;
  if ( service_data && command_data && command_data -> reassemble_data_length >= command_data -> data_length && frame_number == command_data -> completed_in_frame ) {
  tvbuff_t * next_tvb ;
```

## [33] reveal_clean_12547_17460 | modsecurity_tx_init (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:12547` -> `reveal:train:17460` | **sim**: 0.9992 | **sig_changed**: False | **old_acc**: False (call_target_changed)
- **Summary**: Replaces case-sensitive strstr(transfer_encoding, "chunked") with case-insensitive m_strcasestr(), preventing WAF request-body inspection bypass via mixed-case Transfer-Encoding headers.
```diff
--- reveal:train:12547
+++ reveal:train:17460
@@ -13,11 +13,11 @@
  }
  msr -> reqbody_chunked = 0 ;
  msr -> reqbody_should_exist = 0 ;
  if ( msr -> request_content_length == - 1 ) {
  char * transfer_encoding = ( char * ) apr_table_get ( msr -> request_headers , "Transfer-Encoding" ) ;
- if ( ( transfer_encoding != NULL ) && ( strstr ( transfer_encoding , "chunked" ) != NULL ) ) {
+ if ( ( transfer_encoding != NULL ) && ( m_strcasestr ( transfer_encoding , "chunked" ) != NULL ) ) {
  msr -> reqbody_should_exist = 1 ;
  msr -> reqbody_chunked = 1 ;
  }
  }
  else {
```

## [34] reveal_clean_12578_17179 | proc_connectinfo (debian) | cat=uninitialized_memory (CWE-457/908)
- **IDs**: `reveal:train:12578` -> `reveal:train:17179` | **sim**: 0.8511 | **sig_changed**: False | **old_acc**: True (size_clamped)
- **Summary**: Replaces designated struct initializer with memset(&ci, 0, sizeof(ci)) before populating fields and calling copy_to_user(), preventing kernel stack struct padding disclosure.
```diff
--- reveal:train:12578
+++ reveal:train:17179
@@ -1,7 +1,8 @@
 static int proc_connectinfo ( struct usb_dev_state * ps , void __user * arg ) {
- struct usbdevfs_connectinfo ci = {
- . devnum = ps -> dev -> devnum , . slow = ps -> dev -> speed == USB_SPEED_LOW }
- ;
+ struct usbdevfs_connectinfo ci ;
+ memset ( & ci , 0 , sizeof ( ci ) ) ;
+ ci . devnum = ps -> dev -> devnum ;
+ ci . slow = ps -> dev -> speed == USB_SPEED_LOW ;
  if ( copy_to_user ( arg , & ci , sizeof ( ci ) ) ) return - EFAULT ;
  return 0 ;
  }
```

## [35] reveal_clean_12602_6918 | SPL_METHOD(SplFileObject,fread) (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:12602` -> `reveal:train:6918` | **sim**: 0.9191 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Adds an upper bound check if (length > INT_MAX) before emalloc(length + 1) and php_stream_read(..., length), preventing integer overflow/signedness truncation when storing the result into Z_STRLEN_P(return_value).
```diff
--- reveal:train:12602
+++ reveal:train:6918
@@ -6,10 +6,14 @@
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

## [36] reveal_clean_12647_13481 | s_aes_process (debian) | cat=uninitialized_memory (CWE-457/908)
- **IDs**: `reveal:train:12647` -> `reveal:train:13481` | **sim**: 0.9839 | **sig_changed**: False | **old_acc**: True (zero_init)
- **Summary**: Zero-initializes state->ctx via memset(state->ctx, 0x00, sizeof(aes_context)) immediately after gs_alloc_bytes_immovable(), preventing use of uninitialized heap memory if key validation fails or fields remain unset.
```diff
--- reveal:train:12647
+++ reveal:train:13481
@@ -17,10 +17,11 @@
  state -> ctx = ( aes_context * ) gs_alloc_bytes_immovable ( state -> memory , sizeof ( aes_context ) , "aes context structure" ) ;
  if ( state -> ctx == NULL ) {
  gs_throw ( gs_error_VMerror , "could not allocate aes context" ) ;
  return ERRC ;
  }
+ memset ( state -> ctx , 0x00 , sizeof ( aes_context ) ) ;
  if ( state -> keylength < 1 || state -> keylength > SAES_MAX_KEYLENGTH ) {
  gs_throw1 ( gs_error_rangecheck , "invalid aes key length (%d bytes)" , state -> keylength ) ;
  return ERRC ;
  }
  aes_setkey_dec ( state -> ctx , state -> key , state -> keylength * 8 ) ;
```

## [37] reveal_clean_12769_2173 | srtp_unprotect (chrome) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:12769` -> `reveal:train:2173` | **sim**: 0.9982 | **sig_changed**: False | **old_acc**: False (code_modified)
- **Summary**: Checks enc_start against (uint8_t*)hdr + (*pkt_octet_len - tag_len) instead of *pkt_octet_len, preventing unsigned uint32_t underflow of enc_octet_len passed to cipher_decrypt().
```diff
--- reveal:train:12769
+++ reveal:train:2173
@@ -61,11 +61,11 @@
  enc_start = ( uint32_t * ) hdr + uint32s_in_rtp_header + hdr -> cc ;
  if ( hdr -> x == 1 ) {
  srtp_hdr_xtnd_t * xtn_hdr = ( srtp_hdr_xtnd_t * ) enc_start ;
  enc_start += ( ntohs ( xtn_hdr -> length ) + 1 ) ;
  }
- if ( ! ( ( uint8_t * ) enc_start < ( uint8_t * ) hdr + * pkt_octet_len ) ) return err_status_parse_err ;
+ if ( ! ( ( uint8_t * ) enc_start < ( uint8_t * ) hdr + ( * pkt_octet_len - tag_len ) ) ) return err_status_parse_err ;
  enc_octet_len = ( uint32_t ) ( * pkt_octet_len - tag_len - ( ( uint8_t * ) enc_start - ( uint8_t * ) hdr ) ) ;
  }
  else {
  enc_start = NULL ;
  }
```

## [38] reveal_clean_12783_18170 | i_alloc_byte_array (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:12783` -> `reveal:train:18170` | **sim**: 0.887 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Validates num_elements * elt_size via alloc_array_check_size(num_elements, elt_size, &lsize) before calling alloc_obj(), preventing integer overflow leading to an undersized heap allocation.
```diff
--- reveal:train:12783
+++ reveal:train:18170
@@ -1,8 +1,10 @@
 static byte * i_alloc_byte_array ( gs_memory_t * mem , uint num_elements , uint elt_size , client_name_t cname ) {
  gs_ref_memory_t * const imem = ( gs_ref_memory_t * ) mem ;
  obj_header_t * obj ;
+ ulong lsize ;
  # ifdef MEMENTO if ( Memento_failThisEvent ( ) ) return NULL ;
- # endif obj = alloc_obj ( imem , ( ulong ) num_elements * elt_size , & st_bytes , ALLOC_DIRECT , cname ) ;
+ # endif if ( alloc_array_check_size ( num_elements , elt_size , & lsize ) == false ) return NULL ;
+ obj = alloc_obj ( imem , lsize , & st_bytes , ALLOC_DIRECT , cname ) ;
  if_debug6m ( 'A' , mem , "[a%d:+b.]%s -bytes-*(%lu=%u*%u) = 0x%lx\n" , alloc_trace_space ( imem ) , client_name_string ( cname ) , ( ulong ) num_elements * elt_size , num_elements , elt_size , ( ulong ) obj ) ;
  return ( byte * ) obj ;
  }
```

## [39] reveal_clean_12915_13510 | de_sub_addr (debian) | cat=off_by_one_boundary (CWE-193)
- **IDs**: `reveal:train:12915` -> `reveal:train:13510` | **sim**: 0.9975 | **sig_changed**: False | **old_acc**: False (code_modified)
- **Summary**: Increases wmem_alloc() size for *extracted_address from ia5_string_len to ia5_string_len + 1 before IA5_7BIT_decode(), preventing a 1-byte heap buffer overflow from the NUL terminator.
```diff
--- reveal:train:12915
+++ reveal:train:13510
@@ -19,11 +19,11 @@
  curr_offset ++ ;
  NO_MORE_DATA_CHECK ( len ) ;
  if ( afi == 0x50 ) {
  ia5_string_len = len - ( curr_offset - offset ) ;
  ia5_string = ( guint8 * ) tvb_memdup ( wmem_packet_scope ( ) , tvb , curr_offset , ia5_string_len ) ;
- * extracted_address = ( gchar * ) wmem_alloc ( wmem_packet_scope ( ) , ia5_string_len ) ;
+ * extracted_address = ( gchar * ) wmem_alloc ( wmem_packet_scope ( ) , ia5_string_len + 1 ) ;
  invalid_ia5_char = FALSE ;
  for ( i = 0 ;
  i < ia5_string_len ;
  i ++ ) {
  dig1 = ( ia5_string [ i ] & 0xf0 ) >> 4 ;
```

## [40] reveal_clean_13020_2455 | lexescape (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:13020` -> `reveal:train:2455` | **sim**: 0.9872 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Adds c < CHR_MIN || c > CHR_MAX validation after lexdigits() for \u, \U, and \x escapes in lexescape(), rejecting out-of-range character values that can cause out-of-bounds regex table access.
```diff
--- reveal:train:13020
+++ reveal:train:2455
@@ -51,15 +51,15 @@
  RETV ( CCLASS , 'S' ) ;
  break ;
  case CHR ( 't' ) : RETV ( PLAIN , CHR ( '\t' ) ) ;
  break ;
  case CHR ( 'u' ) : c = lexdigits ( v , 16 , 4 , 4 ) ;
- if ( ISERR ( ) ) FAILW ( REG_EESCAPE ) ;
+ if ( ISERR ( ) || c < CHR_MIN || c > CHR_MAX ) FAILW ( REG_EESCAPE ) ;
  RETV ( PLAIN , c ) ;
  break ;
  case CHR ( 'U' ) : c = lexdigits ( v , 16 , 8 , 8 ) ;
- if ( ISERR ( ) ) FAILW ( REG_EESCAPE ) ;
+ if ( ISERR ( ) || c < CHR_MIN || c > CHR_MAX ) FAILW ( REG_EESCAPE ) ;
  RETV ( PLAIN , c ) ;
  break ;
  case CHR ( 'v' ) : RETV ( PLAIN , CHR ( '\v' ) ) ;
  break ;
  case CHR ( 'w' ) : NOTE ( REG_ULOCALE ) ;
@@ -68,11 +68,11 @@
  case CHR ( 'W' ) : NOTE ( REG_ULOCALE ) ;
  RETV ( CCLASS , 'W' ) ;
  break ;
  case CHR ( 'x' ) : NOTE ( REG_UUNPORT ) ;
  c = lexdigits ( v , 16 , 1 , 255 ) ;
- if ( ISERR ( ) ) FAILW ( REG_EESCAPE ) ;
+ if ( ISERR ( ) || c < CHR_MIN || c > CHR_MAX ) FAILW ( REG_EESCAPE ) ;
  RETV ( PLAIN , c ) ;
  break ;
  case CHR ( 'y' ) : NOTE ( REG_ULOCALE ) ;
  RETV ( WBDRY , 0 ) ;
  break ;
```

## [41] reveal_clean_13161_17984 | xmlHashCopy (chrome) | cat=null_pointer_dereference (CWE-476)
- **IDs**: `reveal:train:13161` -> `reveal:train:17984` | **sim**: 0.9674 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Adds if (ret == NULL) return (NULL); after xmlHashCreate(table->size) in xmlHashCopy(), preventing NULL pointer dereference at xmlHashAddEntry3(ret, ...) and ret->nbElems.
```diff
--- reveal:train:13161
+++ reveal:train:17984
@@ -4,10 +4,11 @@
  xmlHashEntryPtr next ;
  xmlHashTablePtr ret ;
  if ( table == NULL ) return ( NULL ) ;
  if ( f == NULL ) return ( NULL ) ;
  ret = xmlHashCreate ( table -> size ) ;
+ if ( ret == NULL ) return ( NULL ) ;
  if ( table -> table ) {
  for ( i = 0 ;
  i < table -> size ;
  i ++ ) {
  if ( table -> table [ i ] . valid == 0 ) continue ;
```

## [42] reveal_clean_13167_2407 | read_gab2_sub (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:13167` -> `reveal:train:2407` | **sim**: 0.9753 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Restricts probed sub_demuxer->name to "srt" or "ass" before calling avformat_open_input() in read_gab2_sub(), preventing arbitrary demuxer invocation from crafted AVI GAB2 subtitle chunks.
```diff
--- reveal:train:13167
+++ reveal:train:2407
@@ -22,10 +22,11 @@
  if ( ! pd . buf ) goto error ;
  memcpy ( pd . buf , pb -> buf_ptr , size ) ;
  sub_demuxer = av_probe_input_format2 ( & pd , 1 , & score ) ;
  av_freep ( & pd . buf ) ;
  if ( ! sub_demuxer ) goto error ;
+ if ( strcmp ( sub_demuxer -> name , "srt" ) && strcmp ( sub_demuxer -> name , "ass" ) ) goto error ;
  if ( ! ( ast -> sub_ctx = avformat_alloc_context ( ) ) ) goto error ;
  ast -> sub_ctx -> pb = pb ;
  if ( ff_copy_whiteblacklists ( ast -> sub_ctx , s ) < 0 ) goto error ;
  if ( ! avformat_open_input ( & ast -> sub_ctx , "" , sub_demuxer , NULL ) ) {
  if ( ast -> sub_ctx -> nb_streams != 1 ) goto error ;
```

## [43] reveal_clean_13236_10986 | rtp_packetize_xiph_config (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:13236` -> `reveal:train:10986` | **sim**: 0.9735 | **sig_changed**: False | **old_acc**: True (resource_release)
- **Summary**: Replaces unbounded stack VLA char b64[len + 1] (derived from fmtp input) with checked heap allocation malloc(len + 1) and free(b64), preventing stack buffer overflow.
```diff
--- reveal:train:13236
+++ reveal:train:10986
@@ -5,17 +5,19 @@
  start += sizeof ( "configuration=" ) - 1 ;
  char * end = strchr ( start , ';
 ' ) ;
  assert ( end != NULL ) ;
  size_t len = end - start ;
- char b64 [ len + 1 ] ;
+ char * b64 = malloc ( len + 1 ) ;
+ if ( ! b64 ) return VLC_EGENERIC ;
  memcpy ( b64 , start , len ) ;
  b64 [ len ] = '\0' ;
  int i_max = rtp_mtu ( id ) - 6 ;
  uint8_t * p_orig , * p_data ;
  int i_data ;
  i_data = vlc_b64_decode_binary ( & p_orig , b64 ) ;
+ free ( b64 ) ;
  if ( i_data <= 9 ) {
  free ( p_orig ) ;
  return VLC_EGENERIC ;
  }
  p_data = p_orig + 9 ;
```

## [44] reveal_clean_13290_16840 | jpc_qmfb_split_colres (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:13290` -> `reveal:train:16840` | **sim**: 0.9948 | **sig_changed**: False | **old_acc**: False (argument_changed)
- **Summary**: Changes jas_alloc2(bufsize, sizeof(jpc_fix_t)) to jas_alloc3(bufsize, numcols, sizeof(jpc_fix_t)) in jpc_qmfb_split_colres(), preventing heap buffer overflow when copying numcols elements per row.
```diff
--- reveal:train:13290
+++ reveal:train:16840
@@ -9,11 +9,11 @@
  register int n ;
  register int i ;
  int m ;
  int hstartcol ;
  if ( bufsize > QMFB_SPLITBUFSIZE ) {
- if ( ! ( buf = jas_alloc2 ( bufsize , sizeof ( jpc_fix_t ) ) ) ) {
+ if ( ! ( buf = jas_alloc3 ( bufsize , numcols , sizeof ( jpc_fix_t ) ) ) ) {
  abort ( ) ;
  }
  }
  if ( numrows >= 2 ) {
  hstartcol = ( numrows + 1 - parity ) >> 1 ;
```

## [45] reveal_clean_13437_3948 | xps_parse_gradient_stops (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:13437` -> `reveal:train:3948` | **sim**: 0.9989 | **sig_changed**: False | **old_acc**: False (code_modified)
- **Summary**: Increases stack buffer float sample[8] to float sample[FZ_MAX_COLORS] before passing it to xps_parse_color(), preventing stack buffer overflow for colorspaces with more than 7 components.
```diff
--- reveal:train:13437
+++ reveal:train:3948
@@ -1,8 +1,8 @@
 static int xps_parse_gradient_stops ( xps_document * doc , char * base_uri , fz_xml * node , struct stop * stops , int maxcount ) {
  fz_colorspace * colorspace ;
- float sample [ 8 ] ;
+ float sample [ FZ_MAX_COLORS ] ;
  float rgb [ 3 ] ;
  int before , after ;
  int count ;
  int i ;
  maxcount -= 2 ;
```

## [46] reveal_clean_13531_460 | ksba_oid_to_str (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:13531` -> `reveal:train:460` | **sim**: 0.9865 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Adds if (val < 80) goto badoid; before val -= 80 in ksba_oid_to_str(), preventing unsigned long underflow on malformed OID bytes (e.g. 0x80) that caused sprintf() to overflow the allocated heap buffer.
```diff
--- reveal:train:13531
+++ reveal:train:460
@@ -17,10 +17,11 @@
  while ( ( buf [ n ] & 0x80 ) && ++ n < length ) {
  if ( ( val & valmask ) ) goto badoid ;
  val <<= 7 ;
  val |= buf [ n ] & 0x7f ;
  }
+ if ( val < 80 ) goto badoid ;
  val -= 80 ;
  sprintf ( p , "2.%lu" , val ) ;
  p += strlen ( p ) ;
  }
  for ( n ++ ;
```

## [47] reveal_clean_13640_7344 | parse_content_type (debian) | cat=memory_resource_leak (CWE-401/772)
- **IDs**: `reveal:train:13640` -> `reveal:train:7344` | **sim**: 0.9571 | **sig_changed**: False | **old_acc**: False (call_added)
- **Summary**: Calls rfc822_parser_deinit(&parser) on both the error return path and normal exit in parse_content_type(), fixing a parser resource/memory leak.
```diff
--- reveal:train:13640
+++ reveal:train:7344
@@ -7,16 +7,20 @@
  rfc822_parser_init ( & parser , hdr -> full_value , hdr -> full_value_len , NULL ) ;
  rfc822_skip_lwsp ( & parser ) ;
  str = t_str_new ( 64 ) ;
  ret = rfc822_parse_content_type ( & parser , str ) ;
  ctx -> content_type = i_strdup ( str_c ( str ) ) ;
- if ( ret < 0 ) return ;
+ if ( ret < 0 ) {
+ rfc822_parser_deinit ( & parser ) ;
+ return ;
+ }
  rfc2231_parse ( & parser , & results ) ;
  for ( ;
  * results != NULL ;
  results += 2 ) {
  if ( strcasecmp ( results [ 0 ] , "charset" ) == 0 ) {
  ctx -> content_charset = i_strdup ( results [ 1 ] ) ;
  break ;
  }
  }
+ rfc822_parser_deinit ( & parser ) ;
  }
```

## [48] reveal_clean_13652_8445 | dissect_usb_ms_bulk (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:13652` -> `reveal:train:8445` | **sim**: 0.9899 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Sets usb_conv_info->class_data_type = USB_CONV_MASS_STORAGE upon allocation and returns early if class_data_type mismatches, preventing type confusion when casting usb_conv_info->class_data.
```diff
--- reveal:train:13652
+++ reveal:train:8445
@@ -14,10 +14,14 @@
  if ( ! usb_ms_conv_info ) {
  usb_ms_conv_info = wmem_new ( wmem_file_scope ( ) , usb_ms_conv_info_t ) ;
  usb_ms_conv_info -> itl = wmem_tree_new ( wmem_file_scope ( ) ) ;
  usb_ms_conv_info -> itlq = wmem_tree_new ( wmem_file_scope ( ) ) ;
  usb_conv_info -> class_data = usb_ms_conv_info ;
+ usb_conv_info -> class_data_type = USB_CONV_MASS_STORAGE ;
+ }
+ else if ( usb_conv_info -> class_data_type != USB_CONV_MASS_STORAGE ) {
+ return 0 ;
  }
  is_request = ( pinfo -> srcport == NO_ENDPOINT ) ;
  col_set_str ( pinfo -> cinfo , COL_PROTOCOL , "USBMS" ) ;
  col_clear ( pinfo -> cinfo , COL_INFO ) ;
  ti = proto_tree_add_protocol_format ( parent_tree , proto_usb_ms , tvb , 0 , - 1 , "USB Mass Storage" ) ;
```

## [49] reveal_clean_13668_6421 | EVP_EncryptUpdate (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:13668` -> `reveal:train:6421` | **sim**: 0.9923 | **sig_changed**: False | **old_acc**: False (code_modified)
- **Summary**: Replaces if (i + inl < bl) with overflow-safe if (bl - i > inl) in EVP_EncryptUpdate(), preventing signed integer overflow with large inl that caused heap buffer overflow in ctx->buf.
```diff
--- reveal:train:13668
+++ reveal:train:6421
@@ -22,11 +22,11 @@
  }
  i = ctx -> buf_len ;
  bl = ctx -> cipher -> block_size ;
  OPENSSL_assert ( bl <= ( int ) sizeof ( ctx -> buf ) ) ;
  if ( i != 0 ) {
- if ( i + inl < bl ) {
+ if ( bl - i > inl ) {
  memcpy ( & ( ctx -> buf [ i ] ) , in , inl ) ;
  ctx -> buf_len += inl ;
  * outl = 0 ;
  return 1 ;
  }
```

## [50] reveal_clean_13717_1479 | parse_wbxml_attribute_list (debian) | cat=infinite_loop_resource_exhaustion (CWE-835/400)
- **IDs**: `reveal:train:13717` -> `reveal:train:1479` | **sim**: 0.9873 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Tracks last_off in parse_wbxml_attribute_list() and throws ReportedBoundsError if (off < last_off), preventing guint32 offset wraparound from causing an infinite loop.
```diff
--- reveal:train:13717
+++ reveal:train:1479
@@ -1,14 +1,15 @@
 static guint32 parse_wbxml_attribute_list ( proto_tree * tree , tvbuff_t * tvb , guint32 offset , guint32 str_tbl , guint8 level , guint8 * codepage_attr ) {
  guint32 tvb_len = tvb_reported_length ( tvb ) ;
- guint32 off = offset ;
+ guint32 off = offset , last_off ;
  guint32 len ;
  guint str_len ;
  guint32 ent ;
  guint32 idx ;
  guint8 peek ;
  DebugLog ( ( "parse_wbxml_attr (level = %u, offset = %u)\n" , level , offset ) ) ;
+ last_off = off ;
  while ( off < tvb_len ) {
  peek = tvb_get_guint8 ( tvb , off ) ;
  DebugLog ( ( "ATTR: (top of while) level = %3u, peek = 0x%02X, " "off = %u, tvb_len = %u\n" , level , peek , off , tvb_len ) ) ;
  if ( ( peek & 0x3F ) < 5 ) switch ( peek ) {
  case 0x00 : * codepage_attr = tvb_get_guint8 ( tvb , off + 1 ) ;
@@ -72,9 +73,13 @@
  else {
  proto_tree_add_text ( tree , tvb , off , 1 , " %3d | Attr | A %3d " "| Known attrStart 0x%02X " "| %sattrStart_0x%02X" , level , * codepage_attr , peek & 0x7f , Indent ( level ) , peek ) ;
  off ++ ;
  }
  }
+ if ( off < last_off ) {
+ THROW ( ReportedBoundsError ) ;
+ }
+ last_off = off ;
  }
  DebugLog ( ( "ATTR: level = %u, Return: len = %u (end of function body)\n" , level , off - offset ) ) ;
  return ( off - offset ) ;
  }
```

## [51] reveal_clean_13897_1915 | zsethalftone5 (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:13897` -> `reveal:train:1915` | **sim**: 0.9839 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Moves dict_first(op) and r_space_index(op - 1) after ref_stack_count(&o_stack) < 2 and check_type(..., t_dictionary) checks in zsethalftone5(), preventing stack underflow and type confusion.
```diff
--- reveal:train:13897
+++ reveal:train:1915
@@ -11,18 +11,23 @@
  ref sprocs [ GS_CLIENT_COLOR_MAX_COMPONENTS + 1 ] ;
  ref tprocs [ GS_CLIENT_COLOR_MAX_COMPONENTS + 1 ] ;
  gs_memory_t * mem ;
  uint edepth = ref_stack_count ( & e_stack ) ;
  int npop = 2 ;
- int dict_enum = dict_first ( op ) ;
+ int dict_enum ;
  ref rvalue [ 2 ] ;
  int cname , colorant_number ;
  byte * pname ;
  uint name_size ;
  int halftonetype , type = 0 ;
  gs_gstate * pgs = igs ;
- int space_index = r_space_index ( op - 1 ) ;
+ int space_index ;
+ if ( ref_stack_count ( & o_stack ) < 2 ) return_error ( gs_error_stackunderflow ) ;
+ check_type ( * op , t_dictionary ) ;
+ check_type ( * ( op - 1 ) , t_dictionary ) ;
+ dict_enum = dict_first ( op ) ;
+ space_index = r_space_index ( op - 1 ) ;
  mem = ( gs_memory_t * ) idmemory -> spaces_indexed [ space_index ] ;
  check_type ( * op , t_dictionary ) ;
  check_dict_read ( * op ) ;
  check_type ( op [ - 1 ] , t_dictionary ) ;
  check_dict_read ( op [ - 1 ] ) ;
```

## [52] reveal_clean_13913_1773 | elf_get_dynamic_info (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:13913` -> `reveal:train:1773` | **sim**: 0.9821 | **sig_changed**: False | **old_acc**: True (condition_added)
- **Summary**: Replaces 32-bit (Elf32_Word) casts with width-appropriate d_tag_utype (Elf64_Xword on 64-bit) in elf_get_dynamic_info(), preventing 64-bit d_tag truncation from bypassing bounds checks and causing out-of-bounds writes into info[].
```diff
--- reveal:train:13913
+++ reveal:train:1773
@@ -1,17 +1,19 @@
 static # else auto # endif inline void __attribute__ ( ( unused , always_inline ) ) elf_get_dynamic_info ( struct link_map * l , ElfW ( Dyn ) * temp ) {
  ElfW ( Dyn ) * dyn = l -> l_ld ;
  ElfW ( Dyn ) * * info ;
- # ifndef RTLD_BOOTSTRAP if ( dyn == NULL ) return ;
+ # if __ELF_NATIVE_CLASS == 32 typedef Elf32_Word d_tag_utype ;
+ # elif __ELF_NATIVE_CLASS == 64 typedef Elf64_Xword d_tag_utype ;
+ # endif # ifndef RTLD_BOOTSTRAP if ( dyn == NULL ) return ;
  # endif info = l -> l_info ;
  while ( dyn -> d_tag != DT_NULL ) {
- if ( ( Elf32_Word ) dyn -> d_tag < DT_NUM ) info [ dyn -> d_tag ] = dyn ;
+ if ( ( d_tag_utype ) dyn -> d_tag < DT_NUM ) info [ dyn -> d_tag ] = dyn ;
  else if ( dyn -> d_tag >= DT_LOPROC && dyn -> d_tag < DT_LOPROC + DT_THISPROCNUM ) info [ dyn -> d_tag - DT_LOPROC + DT_NUM ] = dyn ;
- else if ( ( Elf32_Word ) DT_VERSIONTAGIDX ( dyn -> d_tag ) < DT_VERSIONTAGNUM ) info [ VERSYMIDX ( dyn -> d_tag ) ] = dyn ;
- else if ( ( Elf32_Word ) DT_EXTRATAGIDX ( dyn -> d_tag ) < DT_EXTRANUM ) info [ DT_EXTRATAGIDX ( dyn -> d_tag ) + DT_NUM + DT_THISPROCNUM + DT_VERSIONTAGNUM ] = dyn ;
- else if ( ( Elf32_Word ) DT_VALTAGIDX ( dyn -> d_tag ) < DT_VALNUM ) info [ DT_VALTAGIDX ( dyn -> d_tag ) + DT_NUM + DT_THISPROCNUM + DT_VERSIONTAGNUM + DT_EXTRANUM ] = dyn ;
- else if ( ( Elf32_Word ) DT_ADDRTAGIDX ( dyn -> d_tag ) < DT_ADDRNUM ) info [ DT_ADDRTAGIDX ( dyn -> d_tag ) + DT_NUM + DT_THISPROCNUM + DT_VERSIONTAGNUM + DT_EXTRANUM + DT_VALNUM ] = dyn ;
+ else if ( ( d_tag_utype ) DT_VERSIONTAGIDX ( dyn -> d_tag ) < DT_VERSIONTAGNUM ) info [ VERSYMIDX ( dyn -> d_tag ) ] = dyn ;
+ else if ( ( d_tag_utype ) DT_EXTRATAGIDX ( dyn -> d_tag ) < DT_EXTRANUM ) info [ DT_EXTRATAGIDX ( dyn -> d_tag ) + DT_NUM + DT_THISPROCNUM + DT_VERSIONTAGNUM ] = dyn ;
+ else if ( ( d_tag_utype ) DT_VALTAGIDX ( dyn -> d_tag ) < DT_VALNUM ) info [ DT_VALTAGIDX ( dyn -> d_tag ) + DT_NUM + DT_THISPROCNUM + DT_VERSIONTAGNUM + DT_EXTRANUM ] = dyn ;
+ else if ( ( d_tag_utype ) DT_ADDRTAGIDX ( dyn -> d_tag ) < DT_ADDRNUM ) info [ DT_ADDRTAGIDX ( dyn -> d_tag ) + DT_NUM + DT_THISPROCNUM + DT_VERSIONTAGNUM + DT_EXTRANUM + DT_VALNUM ] = dyn ;
  ++ dyn ;
  }
  # define DL_RO_DYN_TEMP_CNT 8 # ifndef DL_RO_DYN_SECTION if ( l -> l_addr != 0 ) {
  ElfW ( Addr ) l_addr = l -> l_addr ;
  int cnt = 0 ;
```

## [53] reveal_clean_14167_3986 | dissect_pvfs2_getconfig_response (debian) | cat=null_pointer_dereference (CWE-476)
- **IDs**: `reveal:train:14167` -> `reveal:train:3986` | **sim**: 0.9909 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Adds if (!ptr) return offset; after tvb_get_ptr(tvb, offset, total_config_bytes) in dissect_pvfs2_getconfig_response(), preventing NULL pointer dereference at *ptr != '\n'.
```diff
--- reveal:train:14167
+++ reveal:train:3986
@@ -17,10 +17,13 @@
  offset += 4 ;
  total_config_bytes = tvb_get_letohl ( tvb , offset ) ;
  proto_tree_add_item ( tree , hf_pvfs_getconfig_response_config_bytes , tvb , offset , 4 , ENC_LITTLE_ENDIAN ) ;
  offset += 4 ;
  ptr = tvb_get_ptr ( tvb , offset , total_config_bytes ) ;
+ if ( ! ptr ) {
+ return offset ;
+ }
  length_remaining = tvb_captured_length_remaining ( tvb , offset ) ;
  if ( length_remaining < total_config_bytes ) {
  total_config_bytes = length_remaining ;
  }
  bytes_processed = 0 ;
```

## [54] reveal_clean_14420_16412 | mode (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:14420` -> `reveal:train:16412` | **sim**: 0.9971 | **sig_changed**: False | **old_acc**: False (bounds_check)
- **Summary**: Adds bounds checks before subtracting EVP_GCM_TLS_EXPLICIT_IV_LEN / EVP_GCM_TLS_TAG_LEN and EVP_CCM_TLS_EXPLICIT_IV_LEN / cctx->M in EVP_CTRL_AEAD_TLS1_AAD, preventing unsigned integer underflow of len.
```diff
--- reveal:train:14420
+++ reveal:train:16412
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

## [55] reveal_clean_14508_15319 | dissect_segment_ofstable (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:14508` -> `reveal:train:15319` | **sim**: 0.9669 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Adds if (id_list[idx] < 0 || ofs_list[idx] < 0) THROW(ReportedBoundsError) in dissect_segment_ofstable(), preventing negative signed values from causing out-of-bounds heap writes into ofs_table->offset_list[id_list[idx]].
```diff
--- reveal:train:14508
+++ reveal:train:15319
@@ -1,11 +1,10 @@
 static int dissect_segment_ofstable ( tvbuff_t * tvb , int offset , packet_info * pinfo _U_ , proto_tree * tree , lbmpdm_offset_table_t * * offset_table , int encoding ) {
  proto_item * subtree_item = NULL ;
  proto_tree * subtree = NULL ;
  int datalen = 0 ;
  int seglen = 0 ;
- int datalen_remaining = 0 ;
  int ofs = 0 ;
  int field_count = 0 ;
  int idx ;
  gint32 * id_list = NULL ;
  gint32 * ofs_list = NULL ;
@@ -26,23 +25,25 @@
  idx < field_count ;
  ++ idx ) {
  id_list [ idx ] = - 1 ;
  ofs_list [ idx ] = - 1 ;
  }
- datalen_remaining = datalen ;
  ofs = offset + L_LBMPDM_SEG_HDR_T ;
  for ( idx = 0 ;
- ( idx < field_count ) && ( datalen_remaining >= L_LBMPDM_OFFSET_ENTRY_T ) ;
+ idx < field_count ;
  idx ++ , ofs += L_LBMPDM_OFFSET_ENTRY_T ) {
  proto_item * offset_item = NULL ;
  proto_tree * offset_tree = NULL ;
  offset_item = proto_tree_add_item ( subtree , hf_lbmpdm_offset_entry , tvb , ofs , L_LBMPDM_OFFSET_ENTRY_T , ENC_NA ) ;
  offset_tree = proto_item_add_subtree ( offset_item , ett_lbmpdm_offset_entry ) ;
  proto_tree_add_item ( offset_tree , hf_lbmpdm_offset_entry_id , tvb , ofs + O_LBMPDM_OFFSET_ENTRY_T_ID , L_LBMPDM_OFFSET_ENTRY_T_ID , encoding ) ;
  id_list [ idx ] = ( gint32 ) lbmpdm_fetch_uint32_encoded ( tvb , ofs + O_LBMPDM_OFFSET_ENTRY_T_ID , encoding ) ;
  proto_tree_add_item ( offset_tree , hf_lbmpdm_offset_entry_offset , tvb , ofs + O_LBMPDM_OFFSET_ENTRY_T_OFFSET , L_LBMPDM_OFFSET_ENTRY_T_OFFSET , encoding ) ;
  ofs_list [ idx ] = ( gint32 ) lbmpdm_fetch_uint32_encoded ( tvb , ofs + O_LBMPDM_OFFSET_ENTRY_T_OFFSET , encoding ) ;
+ if ( id_list [ idx ] < 0 || ofs_list [ idx ] < 0 ) {
+ THROW ( ReportedBoundsError ) ;
+ }
  if ( id_list [ idx ] > max_index ) {
  max_index = id_list [ idx ] ;
  }
  if ( ofs_list [ idx ] < min_offset ) {
  min_offset = ofs_list [ idx ] ;
```

## [56] reveal_clean_14527_15088 | archive_read_format_cpio_read_header (debian) | cat=infinite_loop_resource_exhaustion (CWE-835/400)
- **IDs**: `reveal:train:14527` -> `reveal:train:15088` | **sim**: 0.9674 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Rejects cpio symlink entries with cpio->entry_bytes_remaining > 1024 * 1024 before __archive_read_ahead() and symlink allocation, preventing unbounded memory exhaustion/DoS.
```diff
--- reveal:train:14527
+++ reveal:train:15088
@@ -27,10 +27,14 @@
  r = ARCHIVE_WARN ;
  }
  cpio -> entry_offset = 0 ;
  __archive_read_consume ( a , namelength + name_pad ) ;
  if ( archive_entry_filetype ( entry ) == AE_IFLNK ) {
+ if ( cpio -> entry_bytes_remaining > 1024 * 1024 ) {
+ archive_set_error ( & a -> archive , ENOMEM , "Rejecting malformed cpio archive: symlink contents exceed 1 megabyte" ) ;
+ return ( ARCHIVE_FATAL ) ;
+ }
  h = __archive_read_ahead ( a , ( size_t ) cpio -> entry_bytes_remaining , NULL ) ;
  if ( h == NULL ) return ( ARCHIVE_FATAL ) ;
  if ( archive_entry_copy_symlink_l ( entry , ( const char * ) h , ( size_t ) cpio -> entry_bytes_remaining , sconv ) != 0 ) {
  if ( errno == ENOMEM ) {
  archive_set_error ( & a -> archive , ENOMEM , "Can't allocate memory for Linkname" ) ;
```

## [57] reveal_clean_14543_2804 | create_watching_parent (debian) | cat=concurrency_race_or_locking (CWE-362/667)
- **IDs**: `reveal:train:14543` -> `reveal:train:2804` | **sim**: 0.9791 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Resets child = (pid_t)-1 after waitpid() reaps the child and checks child != (pid_t)-1 before kill(child, SIGTERM/SIGKILL), preventing signaling an already-reaped/reused PID.
```diff
--- reveal:train:14543
+++ reveal:train:2804
@@ -60,24 +60,27 @@
  if ( WIFSIGNALED ( status ) ) {
  fprintf ( stderr , "%s%s\n" , strsignal ( WTERMSIG ( status ) ) , WCOREDUMP ( status ) ? _ ( " (core dumped)" ) : "" ) ;
  status = WTERMSIG ( status ) + 128 ;
  }
  else status = WEXITSTATUS ( status ) ;
+ child = ( pid_t ) - 1 ;
  }
  else if ( caught_signal ) status = caught_signal + 128 ;
  else status = 1 ;
  }
  else status = 1 ;
- if ( caught_signal ) {
+ if ( caught_signal && child != ( pid_t ) - 1 ) {
  fprintf ( stderr , _ ( "\nSession terminated, killing shell..." ) ) ;
  kill ( child , SIGTERM ) ;
  }
  cleanup_pam ( PAM_SUCCESS ) ;
  if ( caught_signal ) {
+ if ( child != ( pid_t ) - 1 ) {
  sleep ( 2 ) ;
  kill ( child , SIGKILL ) ;
  fprintf ( stderr , _ ( " ...killed.\n" ) ) ;
+ }
  switch ( caught_signal ) {
  case SIGTERM : sigaction ( SIGTERM , & oldact [ 0 ] , NULL ) ;
  break ;
  case SIGINT : sigaction ( SIGINT , & oldact [ 1 ] , NULL ) ;
  break ;
```

## [58] reveal_clean_14562_4452 | fz_init_cached_color_converter (debian) | cat=use_after_free_double_free (CWE-416/415)
- **IDs**: `reveal:train:14562` -> `reveal:train:4452` | **sim**: 0.9828 | **sig_changed**: False | **old_acc**: False (statement_added)
- **Summary**: Sets cc->opaque = NULL after freeing cached in fz_catch, eliminating a dangling pointer that could trigger a use-after-free or double-free.
```diff
--- reveal:train:14562
+++ reveal:train:4452
@@ -12,8 +12,9 @@
  }
  fz_catch ( ctx ) {
  fz_drop_color_converter ( ctx , & cached -> base ) ;
  fz_drop_hash_table ( ctx , cached -> hash ) ;
  fz_free ( ctx , cached ) ;
+ cc -> opaque = NULL ;
  fz_rethrow ( ctx ) ;
  }
  }
```

## [59] reveal_clean_14909_3565 | dissect_usb_video_control_interface_descriptor (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:14909` -> `reveal:train:3565` | **sim**: 0.9869 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Records usb_conv_info->class_data_type = USB_CONV_VIDEO and rejects mismatched class_data_type before casting class_data to video_conv_info_t *, preventing type confusion.
```diff
--- reveal:train:14909
+++ reveal:train:3565
@@ -82,10 +82,14 @@
  video_conv_info = ( video_conv_info_t * ) usb_conv_info -> class_data ;
  if ( ! video_conv_info ) {
  video_conv_info = wmem_new ( wmem_file_scope ( ) , video_conv_info_t ) ;
  video_conv_info -> entities = wmem_tree_new ( wmem_file_scope ( ) ) ;
  usb_conv_info -> class_data = video_conv_info ;
+ usb_conv_info -> class_data_type = USB_CONV_VIDEO ;
+ }
+ else if ( usb_conv_info -> class_data_type != USB_CONV_VIDEO ) {
+ return descriptor_len ;
  }
  entity = ( video_entity_t * ) wmem_tree_lookup32 ( video_conv_info -> entities , entity_id ) ;
  if ( ! entity ) {
  entity = wmem_new ( wmem_file_scope ( ) , video_entity_t ) ;
  entity -> entityID = entity_id ;
```

## [60] reveal_clean_14936_9526 | reindex_system_catalogs (debian) | cat=format_string_or_injection (CWE-134/78/89)
- **IDs**: `reveal:train:14936` -> `reveal:train:9526` | **sim**: 0.9911 | **sig_changed**: False | **old_acc**: False (call_added)
- **Summary**: Wraps PQdb(conn) in fmtId() when interpolating the database name into the REINDEX SYSTEM SQL statement, preventing SQL injection.
```diff
--- reveal:train:14936
+++ reveal:train:9526
@@ -4,11 +4,11 @@
  conn = connectDatabase ( dbname , host , port , username , prompt_password , progname , false , false ) ;
  initPQExpBuffer ( & sql ) ;
  appendPQExpBuffer ( & sql , "REINDEX" ) ;
  if ( verbose ) appendPQExpBuffer ( & sql , " (VERBOSE)" ) ;
  appendPQExpBuffer ( & sql , " SYSTEM %s;
-" , PQdb ( conn ) ) ;
+" , fmtId ( PQdb ( conn ) ) ) ;
  if ( ! executeMaintenanceCommand ( conn , sql . data , echo ) ) {
  fprintf ( stderr , _ ( "%s: reindexing of system catalogs failed: %s" ) , progname , PQerrorMessage ( conn ) ) ;
  PQfinish ( conn ) ;
  exit ( 1 ) ;
  }
```

## [61] reveal_clean_14977_14520 | parse_wbxml_tag_defined (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:14977` -> `reveal:train:14520` | **sim**: 0.9941 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Tracks last_off and throws ReportedBoundsError if off < last_off, catching guint32 offset wraparound in the WBXML parsing loop.
```diff
--- reveal:train:14977
+++ reveal:train:14520
@@ -1,8 +1,8 @@
 static guint32 parse_wbxml_tag_defined ( proto_tree * tree , tvbuff_t * tvb , guint32 offset , guint32 str_tbl , guint8 * level , guint8 * codepage_stag , guint8 * codepage_attr , const wbxml_decoding * map ) {
  guint32 tvb_len = tvb_reported_length ( tvb ) ;
- guint32 off = offset ;
+ guint32 off = offset , last_off ;
  guint32 len ;
  guint str_len ;
  guint32 ent ;
  guint32 idx ;
  guint8 peek ;
@@ -12,10 +12,11 @@
  const char * tag_save_literal ;
  const char * tag_new_literal ;
  guint8 parsing_tag_content = FALSE ;
  tag_save_literal = NULL ;
  DebugLog ( ( "parse_wbxml_tag_defined (level = %u, offset = %u)\n" , * level , offset ) ) ;
+ last_off = off ;
  while ( off < tvb_len ) {
  peek = tvb_get_guint8 ( tvb , off ) ;
  DebugLog ( ( "STAG: (top of while) level = %3u, peek = 0x%02X, off = %u, tvb_len = %u\n" , * level , peek , off , tvb_len ) ) ;
  if ( ( peek & 0x3F ) < 4 ) switch ( peek ) {
  case 0x00 : * codepage_stag = tvb_get_guint8 ( tvb , off + 1 ) ;
@@ -198,9 +199,13 @@
  }
  }
  ( * level ) -- ;
  }
  }
+ if ( off < last_off ) {
+ THROW ( ReportedBoundsError ) ;
+ }
+ last_off = off ;
  }
  DebugLog ( ( "STAG: level = %u, Return: len = %u (end of function body)\n" , * level , off - offset ) ) ;
  return ( off - offset ) ;
  }
```

## [62] reveal_clean_15018_922 | selinux_setprocattr (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:15018` -> `reveal:train:922` | **sim**: 0.9967 | **sig_changed**: False | **old_acc**: True (constant_changed)
- **Summary**: Changes str[1] to str[0] in the size-guarded check, fixing a 1-byte out-of-bounds read when size == 1.
```diff
--- reveal:train:15018
+++ reveal:train:922
@@ -12,11 +12,11 @@
  else if ( ! strcmp ( name , "keycreate" ) ) error = current_has_perm ( p , PROCESS__SETKEYCREATE ) ;
  else if ( ! strcmp ( name , "sockcreate" ) ) error = current_has_perm ( p , PROCESS__SETSOCKCREATE ) ;
  else if ( ! strcmp ( name , "current" ) ) error = current_has_perm ( p , PROCESS__SETCURRENT ) ;
  else error = - EINVAL ;
  if ( error ) return error ;
- if ( size && str [ 1 ] && str [ 1 ] != '\n' ) {
+ if ( size && str [ 0 ] && str [ 0 ] != '\n' ) {
  if ( str [ size - 1 ] == '\n' ) {
  str [ size - 1 ] = 0 ;
  size -- ;
  }
  error = security_context_to_sid ( value , size , & sid , GFP_KERNEL ) ;
```

## [63] reveal_clean_15104_12110 | tm_adopt (debian) | cat=auth_access_or_path_validation (CWE-22/285/862)
- **IDs**: `reveal:train:15104` -> `reveal:train:12110` | **sim**: 0.9806 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Adds if (!ispidowner(sid)) return (TM_EPERM); after getsid(pid) to prevent unauthorized users from adopting processes they do not own.
```diff
--- reveal:train:15104
+++ reveal:train:12110
@@ -3,10 +3,11 @@
  int status , ret ;
  pid_t sid ;
  char * env ;
  struct tcp_chan * chan = NULL ;
  sid = getsid ( pid ) ;
+ if ( ! ispidowner ( sid ) ) return ( TM_EPERM ) ;
  if ( init_done ) return TM_BADINIT ;
  init_done = 1 ;
  if ( ( tm_jobid = getenv ( "PBS_JOBID" ) ) == NULL ) tm_jobid = ( char * ) "ADOPT JOB" ;
  tm_jobid_len = strlen ( tm_jobid ) ;
  if ( ( tm_jobcookie = getenv ( "PBS_JOBCOOKIE" ) ) == NULL ) tm_jobcookie = ( char * ) "ADOPT COOKIE" ;
```

## [64] reveal_clean_15141_5709 | crypto_authenticate_and_decrypt (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:15141` -> `reveal:train:5709` | **sim**: 0.9517 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Validates *buf_len > sizeof(struct crypto_config_header) before reading fields through cch, preventing out-of-bounds reads on undersized packets.
```diff
--- reveal:train:15141
+++ reveal:train:5709
@@ -1,8 +1,12 @@
 int crypto_authenticate_and_decrypt ( struct crypto_instance * instance , unsigned char * buf , int * buf_len ) {
  struct crypto_config_header * cch = ( struct crypto_config_header * ) buf ;
  const char * guessed_str ;
+ if ( * buf_len <= sizeof ( struct crypto_config_header ) ) {
+ log_printf ( instance -> log_level_security , "Received message is too short... ignoring" ) ;
+ return ( - 1 ) ;
+ }
  if ( cch -> crypto_cipher_type != CRYPTO_CIPHER_TYPE_2_3 ) {
  guessed_str = NULL ;
  if ( ( cch -> crypto_cipher_type == 0xC0 && cch -> crypto_hash_type == 0x70 ) || ( cch -> crypto_cipher_type == 0x70 && cch -> crypto_hash_type == 0xC0 ) ) {
  guessed_str = "Corosync 3.x" ;
  }
```

## [65] reveal_clean_15157_2761 | mv_read_header (debian) | cat=infinite_loop_resource_exhaustion (CWE-835/400)
- **IDs**: `reveal:train:15157` -> `reveal:train:2761` | **sim**: 0.9941 | **sig_changed**: False | **old_acc**: True (error_check)
- **Summary**: Adds if (avio_feof(pb)) return AVERROR_INVALIDDATA; inside the vst->nb_frames loop to prevent unbounded iteration and memory exhaustion on truncated streams.
```diff
--- reveal:train:15157
+++ reveal:train:2761
@@ -57,10 +57,11 @@
  i < vst -> nb_frames ;
  i ++ ) {
  uint32_t pos = avio_rb32 ( pb ) ;
  uint32_t asize = avio_rb32 ( pb ) ;
  uint32_t vsize = avio_rb32 ( pb ) ;
+ if ( avio_feof ( pb ) ) return AVERROR_INVALIDDATA ;
  avio_skip ( pb , 8 ) ;
  av_add_index_entry ( ast , pos , timestamp , asize , 0 , AVINDEX_KEYFRAME ) ;
  av_add_index_entry ( vst , pos + asize , i , vsize , 0 , AVINDEX_KEYFRAME ) ;
  timestamp += asize / ( ast -> codecpar -> channels * 2 ) ;
  }
```

## [66] reveal_clean_15202_9764 | vout_new_buffer (debian) | cat=input_or_type_validation (CWE-20/843)
- **IDs**: `reveal:train:15202` -> `reveal:train:9764` | **sim**: 0.9797 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Rejects video formats where i_width < i_visible_width or i_height < i_visible_height before requesting video output buffers.
```diff
--- reveal:train:15202
+++ reveal:train:9764
@@ -1,10 +1,10 @@
 static picture_t * vout_new_buffer ( decoder_t * p_dec ) {
  decoder_owner_sys_t * p_owner = p_dec -> p_owner ;
  if ( p_owner -> p_vout == NULL || p_dec -> fmt_out . video . i_width != p_owner -> video . i_width || p_dec -> fmt_out . video . i_height != p_owner -> video . i_height || p_dec -> fmt_out . video . i_visible_width != p_owner -> video . i_visible_width || p_dec -> fmt_out . video . i_visible_height != p_owner -> video . i_visible_height || p_dec -> fmt_out . video . i_x_offset != p_owner -> video . i_x_offset || p_dec -> fmt_out . video . i_y_offset != p_owner -> video . i_y_offset || p_dec -> fmt_out . i_codec != p_owner -> video . i_chroma || ( int64_t ) p_dec -> fmt_out . video . i_sar_num * p_owner -> video . i_sar_den != ( int64_t ) p_dec -> fmt_out . video . i_sar_den * p_owner -> video . i_sar_num || p_dec -> fmt_out . video . orientation != p_owner -> video . orientation ) {
  vout_thread_t * p_vout ;
- if ( ! p_dec -> fmt_out . video . i_width || ! p_dec -> fmt_out . video . i_height ) {
+ if ( ! p_dec -> fmt_out . video . i_width || ! p_dec -> fmt_out . video . i_height || p_dec -> fmt_out . video . i_width < p_dec -> fmt_out . video . i_visible_width || p_dec -> fmt_out . video . i_height < p_dec -> fmt_out . video . i_visible_height ) {
  return NULL ;
  }
  video_format_t fmt = p_dec -> fmt_out . video ;
  fmt . i_chroma = p_dec -> fmt_out . i_codec ;
  p_owner -> video = fmt ;
```

## [67] reveal_clean_15317_2201 | jpc_enc_encodemainbody (debian) | cat=error_return_check (CWE-252/703)
- **IDs**: `reveal:train:15317` -> `reveal:train:2201` | **sim**: 0.9987 | **sig_changed**: False | **old_acc**: False (code_modified)
- **Summary**: Replaces abort() with return -1 when jpc_enc_tile_create fails, preventing a reachable crash/DoS on invalid tile allocation.
```diff
--- reveal:train:15317
+++ reveal:train:2201
@@ -40,11 +40,11 @@
  tileno < JAS_CAST ( int , cp -> numtiles ) ;
  ++ tileno ) {
  tilex = tileno % cp -> numhtiles ;
  tiley = tileno / cp -> numhtiles ;
  if ( ! ( enc -> curtile = jpc_enc_tile_create ( enc -> cp , enc -> image , tileno ) ) ) {
- abort ( ) ;
+ return - 1 ;
  }
  tile = enc -> curtile ;
  if ( jas_getdbglevel ( ) >= 10 ) {
  jpc_enc_dump ( enc ) ;
  }
```

## [68] reveal_clean_15443_7078 | init_t38_info_conv (debian) | cat=null_pointer_dereference (CWE-476)
- **IDs**: `reveal:train:15443` -> `reveal:train:7078` | **sim**: 0.9897 | **sig_changed**: False | **old_acc**: False (null_check)
- **Summary**: Moves p_t38_conv initialization outside if (!p_t38_packet_conv) so p_t38_conv is always non-NULL before dereferencing p_t38_conv->src_t38_info or dst_t38_info.
```diff
--- reveal:train:15443
+++ reveal:train:7078
@@ -20,11 +20,10 @@
  p_conv = find_conversation ( pinfo -> fd -> num , & pinfo -> net_dst , & pinfo -> net_src , pinfo -> ptype , pinfo -> destport , pinfo -> srcport , NO_ADDR_B | NO_PORT_B ) ;
  if ( ! p_conv ) {
  p_conv = conversation_new ( pinfo -> fd -> num , & pinfo -> net_src , & pinfo -> net_dst , pinfo -> ptype , pinfo -> srcport , pinfo -> destport , NO_ADDR_B | NO_PORT_B ) ;
  conversation_set_dissector ( p_conv , t38_udp_handle ) ;
  }
- if ( ! p_t38_packet_conv ) {
  p_t38_conv = ( t38_conv * ) conversation_get_proto_data ( p_conv , proto_t38 ) ;
  if ( ! p_t38_conv ) {
  p_t38_conv = wmem_new ( wmem_file_scope ( ) , t38_conv ) ;
  p_t38_conv -> setup_method [ 0 ] = '\0' ;
  p_t38_conv -> setup_frame_number = 0 ;
@@ -46,10 +45,11 @@
  p_t38_conv -> dst_t38_info . time_first_t4_data = 0 ;
  p_t38_conv -> dst_t38_info . additional_hdlc_data_field_counter = 0 ;
  p_t38_conv -> dst_t38_info . seqnum_prev_data_field = - 1 ;
  conversation_add_proto_data ( p_conv , proto_t38 , p_t38_conv ) ;
  }
+ if ( ! p_t38_packet_conv ) {
  p_t38_packet_conv = wmem_new ( wmem_file_scope ( ) , t38_conv ) ;
  g_strlcpy ( p_t38_packet_conv -> setup_method , p_t38_conv -> setup_method , MAX_T38_SETUP_METHOD_SIZE ) ;
  p_t38_packet_conv -> setup_frame_number = p_t38_conv -> setup_frame_number ;
  memcpy ( & ( p_t38_packet_conv -> src_t38_info ) , & ( p_t38_conv -> src_t38_info ) , sizeof ( t38_conv_info ) ) ;
  memcpy ( & ( p_t38_packet_conv -> dst_t38_info ) , & ( p_t38_conv -> dst_t38_info ) , sizeof ( t38_conv_info ) ) ;
```

## [69] reveal_clean_15552_13617 | rds_inc_info_copy (debian) | cat=uninitialized_memory (CWE-457/908)
- **IDs**: `reveal:train:15552` -> `reveal:train:13617` | **sim**: 0.979 | **sig_changed**: False | **old_acc**: False (statement_added)
- **Summary**: Initializes minfo.flags = 0 before copying the stack-allocated struct rds_info_message to userspace via rds_info_copy, preventing kernel stack information disclosure.
```diff
--- reveal:train:15552
+++ reveal:train:13617
@@ -12,7 +12,8 @@
  minfo . laddr = saddr ;
  minfo . faddr = daddr ;
  minfo . lport = inc -> i_hdr . h_sport ;
  minfo . fport = inc -> i_hdr . h_dport ;
  }
+ minfo . flags = 0 ;
  rds_info_copy ( iter , & minfo , sizeof ( minfo ) ) ;
  }
```

## [70] reveal_clean_15570_607 | cmd_network_add_modify (debian) | cat=use_after_free_double_free (CWE-416/415)
- **IDs**: `reveal:train:15570` -> `reveal:train:607` | **sim**: 0.9938 | **sig_changed**: False | **old_acc**: True (resource_release)
- **Summary**: Reorders printformat(..., name) before cmd_params_free(free_arg), eliminating a use-after-free of name when free_arg is released.
```diff
--- reveal:train:15570
+++ reveal:train:607
@@ -6,12 +6,12 @@
  if ( ! cmd_get_params ( data , & free_arg , 1 | PARAM_FLAG_OPTIONS , "network add" , & optlist , & name ) ) return ;
  if ( * name == '\0' ) cmd_param_error ( CMDERR_NOT_ENOUGH_PARAMS ) ;
  rec = ircnet_find ( name ) ;
  if ( rec == NULL ) {
  if ( add == FALSE ) {
+ printformat ( NULL , NULL , MSGLEVEL_CLIENTNOTICE , IRCTXT_NETWORK_NOT_FOUND , name ) ;
  cmd_params_free ( free_arg ) ;
- printformat ( NULL , NULL , MSGLEVEL_CLIENTNOTICE , IRCTXT_NETWORK_NOT_FOUND , name ) ;
  return ;
  }
  rec = g_new0 ( IRC_CHATNET_REC , 1 ) ;
  rec -> name = g_strdup ( name ) ;
  }
```

## [71] reveal_clean_15761_6457 | ber_get_next (debian) | cat=error_return_check (CWE-252/703)
- **IDs**: `reveal:train:15761` -> `reveal:train:6457` | **sim**: 0.9976 | **sig_changed**: False | **old_acc**: False (call_removed)
- **Summary**: Removes reachable assert(0) before return LBER_DEFAULT at the end of ber_get_next, preventing a process-abort DoS on unexpected BER state.
```diff
--- reveal:train:15761
+++ reveal:train:6457
@@ -144,8 +144,7 @@
  ber_log_printf ( LDAP_DEBUG_TRACE , ber -> ber_debug , "ber_get_next: tag 0x%lx len %ld contents:\n" , ber -> ber_tag , ber -> ber_len ) ;
  ber_log_dump ( LDAP_DEBUG_BER , ber -> ber_debug , ber , 1 ) ;
  }
  return ( ber -> ber_tag ) ;
  }
- assert ( 0 ) ;
  return LBER_DEFAULT ;
  }
```

## [72] reveal_clean_15916_16544 | virtio_balloon_receive_stats (debian) | cat=null_pointer_dereference (CWE-476)
- **IDs**: `reveal:train:15916` -> `reveal:train:16544` | **sim**: 0.9858 | **sig_changed**: False | **old_acc**: False (argument_changed)
- **Summary**: Fixes swapped &stat and offset arguments in iov_to_buf where offset (0/NULL) was passed as the destination buffer pointer.
```diff
--- reveal:train:15916
+++ reveal:train:16544
@@ -5,11 +5,11 @@
  size_t offset = 0 ;
  if ( ! virtqueue_pop ( vq , elem ) ) {
  return ;
  }
  reset_stats ( s ) ;
- while ( iov_to_buf ( elem -> out_sg , elem -> out_num , & stat , offset , sizeof ( stat ) ) == sizeof ( stat ) ) {
+ while ( iov_to_buf ( elem -> out_sg , elem -> out_num , offset , & stat , sizeof ( stat ) ) == sizeof ( stat ) ) {
  uint16_t tag = tswap16 ( stat . tag ) ;
  uint64_t val = tswap64 ( stat . val ) ;
  offset += sizeof ( stat ) ;
  if ( tag < VIRTIO_BALLOON_S_NR ) s -> stats [ tag ] = val ;
  }
```

## [73] reveal_clean_16061_17887 | alloc_addbyter (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:16061` -> `reveal:train:17887` | **sim**: 0.9164 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Computes size_t newsize = infop->alloc * 2 and checks newsize > infop->alloc before realloc, preventing integer overflow wraparound and undersized buffer allocation.
```diff
--- reveal:train:16061
+++ reveal:train:17887
@@ -9,18 +9,19 @@
  }
  infop -> alloc = 32 ;
  infop -> len = 0 ;
  }
  else if ( infop -> len + 1 >= infop -> alloc ) {
- char * newptr ;
- newptr = realloc ( infop -> buffer , infop -> alloc * 2 ) ;
+ char * newptr = NULL ;
+ size_t newsize = infop -> alloc * 2 ;
+ if ( newsize > infop -> alloc ) newptr = realloc ( infop -> buffer , newsize ) ;
  if ( ! newptr ) {
  infop -> fail = 1 ;
  return - 1 ;
  }
  infop -> buffer = newptr ;
- infop -> alloc *= 2 ;
+ infop -> alloc = newsize ;
  }
  infop -> buffer [ infop -> len ] = outc ;
  infop -> len ++ ;
  return outc ;
  }
```

## [74] reveal_clean_16122_2563 | format (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:16122` -> `reveal:train:2563` | **sim**: 0.95 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Checks len >= sizeof(cmd) and len2 >= sizeof(cmd) - len after snprintf/vsnprintf, preventing out-of-bounds &cmd[len] indexing and unsigned size underflow.
```diff
--- reveal:train:16122
+++ reveal:train:2563
@@ -4,14 +4,14 @@
  int len , len2 ;
  va_list ap ;
  command = extcmd_get_name ( id ) ;
  len = snprintf ( cmd , sizeof ( cmd ) - 1 , "[%lu] %s;
 " , time ( NULL ) , command ) ;
- if ( len < 0 ) return ERROR ;
+ if ( len < 0 || len >= sizeof ( cmd ) ) return ERROR ;
  if ( fmt ) {
  va_start ( ap , fmt ) ;
  len2 = vsnprintf ( & cmd [ len ] , sizeof ( cmd ) - len - 1 , fmt , ap ) ;
  va_end ( ap ) ;
- if ( len2 < 0 ) return ERROR ;
+ if ( len2 < 0 || len2 >= sizeof ( cmd ) - len ) return ERROR ;
  }
  return write_command_to_file ( cmd ) ;
  }
```

## [75] reveal_clean_16123_780 | evbuffer_add_vprintf (chrome) | cat=error_return_check (CWE-252/703)
- **IDs**: `reveal:train:16123` -> `reveal:train:780` | **sim**: 0.9788 | **sig_changed**: False | **old_acc**: True (condition_added)
- **Summary**: Checks the return value of initial evbuffer_expand(buf, 64) < 0 and returns -1 on allocation failure instead of proceeding with an unexpanded or NULL buffer.
```diff
--- reveal:train:16123
+++ reveal:train:780
@@ -2,11 +2,11 @@
  char * buffer ;
  size_t space ;
  size_t oldoff = buf -> off ;
  int sz ;
  va_list aq ;
- evbuffer_expand ( buf , 64 ) ;
+ if ( evbuffer_expand ( buf , 64 ) < 0 ) return ( - 1 ) ;
  for ( ;
  ;
  ) {
  size_t used = buf -> misalign + buf -> off ;
  buffer = ( char * ) buf -> buffer + buf -> off ;
```

## [76] reveal_clean_16138_674 | load_tile (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:16138` -> `reveal:train:674` | **sim**: 0.9865 | **sig_changed**: False | **old_acc**: False (call_added)
- **Summary**: Allocates MagickMax(data_length, tile_image->columns * tile_image->rows) elements in AcquireQuantumMemory so the pixel loop cannot read past xcfdata when data_length is smaller than tile dimensions.
```diff
--- reveal:train:16138
+++ reveal:train:674
@@ -3,11 +3,11 @@
  register ssize_t x ;
  register Quantum * q ;
  ssize_t count ;
  unsigned char * graydata ;
  XCFPixelInfo * xcfdata , * xcfodata ;
- xcfdata = ( XCFPixelInfo * ) AcquireQuantumMemory ( data_length , sizeof ( * xcfdata ) ) ;
+ xcfdata = ( XCFPixelInfo * ) AcquireQuantumMemory ( MagickMax ( data_length , tile_image -> columns * tile_image -> rows ) , sizeof ( * xcfdata ) ) ;
  if ( xcfdata == ( XCFPixelInfo * ) NULL ) ThrowBinaryException ( ResourceLimitError , "MemoryAllocationFailed" , image -> filename ) ;
  xcfodata = xcfdata ;
  graydata = ( unsigned char * ) xcfdata ;
  count = ReadBlob ( image , data_length , ( unsigned char * ) xcfdata ) ;
  if ( count != ( ssize_t ) data_length ) ThrowBinaryException ( CorruptImageError , "NotEnoughPixelData" , image -> filename ) ;
```

## [77] reveal_clean_16239_7164 | on_accept (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:16239` -> `reveal:train:7164` | **sim**: 0.9782 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Checks len < offsetof(stroke_msg_t, buffer) before allocating and reading len - sizeof(len) bytes, preventing integer underflow and out-of-bounds buffer access.
```diff
--- reveal:train:16239
+++ reveal:train:7164
@@ -4,10 +4,14 @@
  FILE * out ;
  if ( ! stream -> read_all ( stream , & len , sizeof ( len ) ) ) {
  if ( errno != EWOULDBLOCK ) {
  DBG1 ( DBG_CFG , "reading length of stroke message failed: %s" , strerror ( errno ) ) ;
  }
+ return FALSE ;
+ }
+ if ( len < offsetof ( stroke_msg_t , buffer ) ) {
+ DBG1 ( DBG_CFG , "invalid stroke message length %d" , len ) ;
  return FALSE ;
  }
  msg = malloc ( len + 1 ) ;
  msg -> length = len ;
  if ( ! stream -> read_all ( stream , ( char * ) msg + sizeof ( len ) , len - sizeof ( len ) ) ) {
```

## [78] reveal_clean_16498_1549 | DecodeAsn1DerIA5String (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:16498` -> `reveal:train:1549` | **sim**: 0.9661 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Rejects length == UINT32_MAX before computing length + 1 in SCMalloc(length + 1) and strlcpy, preventing 32-bit unsigned integer wraparound to zero.
```diff
--- reveal:train:16498
+++ reveal:train:1549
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
  a -> type = ASN1_IA5STRING ;
  a -> strlen = length ;
  a -> str = SCMalloc ( length + 1 ) ;
```

## [79] reveal_clean_16699_2826 | key_notify_policy_flush (debian) | cat=uninitialized_memory (CWE-457/908)
- **IDs**: `reveal:train:16699` -> `reveal:train:2826` | **sim**: 0.9784 | **sig_changed**: False | **old_acc**: False (statement_added)
- **Summary**: Initializes hdr->sadb_msg_satype = SADB_SATYPE_UNSPEC in skb_put-allocated sadb_msg before pfkey_broadcast, preventing kernel heap memory disclosure.
```diff
--- reveal:train:16699
+++ reveal:train:2826
@@ -7,9 +7,10 @@
  hdr -> sadb_msg_type = SADB_X_SPDFLUSH ;
  hdr -> sadb_msg_seq = c -> seq ;
  hdr -> sadb_msg_pid = c -> portid ;
  hdr -> sadb_msg_version = PF_KEY_V2 ;
  hdr -> sadb_msg_errno = ( uint8_t ) 0 ;
+ hdr -> sadb_msg_satype = SADB_SATYPE_UNSPEC ;
  hdr -> sadb_msg_len = ( sizeof ( struct sadb_msg ) / sizeof ( uint64_t ) ) ;
  pfkey_broadcast ( skb_out , GFP_ATOMIC , BROADCAST_ALL , NULL , c -> net ) ;
  return 0 ;
  }
```

## [80] reveal_clean_16916_15002 | decode_udvm_literal_operand (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:16916` -> `reveal:train:15002` | **sim**: 0.974 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Checks operand_address >= UDVM_MEMORY_SIZE and returns -1 before indexing buff[operand_address], preventing an out-of-bounds read.
```diff
--- reveal:train:16916
+++ reveal:train:15002
@@ -2,10 +2,11 @@
  guint bytecode ;
  guint16 operand ;
  guint test_bits ;
  guint offset = operand_address ;
  guint8 temp_data ;
+ if ( operand_address >= UDVM_MEMORY_SIZE ) return - 1 ;
  bytecode = buff [ operand_address ] ;
  test_bits = bytecode >> 7 ;
  if ( test_bits == 1 ) {
  test_bits = bytecode >> 6 ;
  if ( test_bits == 2 ) {
```

## [81] reveal_clean_16940_912 | gs_heap_alloc_bytes (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:16940` -> `reveal:train:912` | **sim**: 0.9944 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Checks added <= size before calling malloc(added), catching unsigned wraparound of size + sizeof(gs_malloc_block_t) that would allocate an undersized buffer.
```diff
--- reveal:train:16940
+++ reveal:train:912
@@ -7,11 +7,11 @@
  if ( size > mmem -> limit - sizeof ( gs_malloc_block_t ) ) {
  set_msg ( "exceeded limit" ) ;
  }
  else {
  uint added = size + sizeof ( gs_malloc_block_t ) ;
- if ( mmem -> limit - added < mmem -> used ) set_msg ( "exceeded limit" ) ;
+ if ( added <= size || mmem -> limit - added < mmem -> used ) set_msg ( "exceeded limit" ) ;
  else if ( ( ptr = ( byte * ) Memento_label ( malloc ( added ) , cname ) ) == 0 ) set_msg ( "failed" ) ;
  else {
  gs_malloc_block_t * bp = ( gs_malloc_block_t * ) ptr ;
  set_msg ( ok_msg ) ;
  if ( mmem -> allocated ) mmem -> allocated -> prev = bp ;
```

## [82] reveal_clean_17123_13226 | tipc_nl_compat_link_dump (debian) | cat=buffer_size_or_unsafe_copy (CWE-119/120/131)
- **IDs**: `reveal:train:17123` -> `reveal:train:13226` | **sim**: 0.9846 | **sig_changed**: False | **old_acc**: False (argument_changed)
- **Summary**: Replaces unbounded `strcpy(link_info.str, nla_data(link[TIPC_NLA_LINK_NAME]))` with bounded `nla_strlcpy(..., TIPC_MAX_LINK_NAME)`, preventing a stack buffer overflow from oversized netlink link names.
```diff
--- reveal:train:17123
+++ reveal:train:13226
@@ -5,8 +5,8 @@
  if ( ! attrs [ TIPC_NLA_LINK ] ) return - EINVAL ;
  err = nla_parse_nested ( link , TIPC_NLA_LINK_MAX , attrs [ TIPC_NLA_LINK ] , NULL ) ;
  if ( err ) return err ;
  link_info . dest = nla_get_flag ( link [ TIPC_NLA_LINK_DEST ] ) ;
  link_info . up = htonl ( nla_get_flag ( link [ TIPC_NLA_LINK_UP ] ) ) ;
- strcpy ( link_info . str , nla_data ( link [ TIPC_NLA_LINK_NAME ] ) ) ;
+ nla_strlcpy ( link_info . str , nla_data ( link [ TIPC_NLA_LINK_NAME ] ) , TIPC_MAX_LINK_NAME ) ;
  return tipc_add_tlv ( msg -> rep , TIPC_TLV_LINK_INFO , & link_info , sizeof ( link_info ) ) ;
  }
```

## [83] reveal_clean_17151_12801 | sdp_parse_fmtp_config_h264 (debian) | cat=bounds_check (CWE-125/787)
- **IDs**: `reveal:train:17151` -> `reveal:train:12801` | **sim**: 0.9887 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
- **Summary**: Adds `*value == 0 ||` before indexing `value[strlen(value) - 1]` in `sdp_parse_fmtp_config_h264`, preventing a `size_t` underflow and out-of-bounds read when `value` is an empty string.
```diff
--- reveal:train:17151
+++ reveal:train:12801
@@ -8,11 +8,11 @@
  else if ( ! strcmp ( attr , "profile-level-id" ) ) {
  if ( strlen ( value ) == 6 ) parse_profile_level_id ( s , h264_data , value ) ;
  }
  else if ( ! strcmp ( attr , "sprop-parameter-sets" ) ) {
  int ret ;
- if ( value [ strlen ( value ) - 1 ] == ',' ) {
+ if ( * value == 0 || value [ strlen ( value ) - 1 ] == ',' ) {
  av_log ( s , AV_LOG_WARNING , "Missing PPS in sprop-parameter-sets, ignoring\n" ) ;
  return 0 ;
  }
  par -> extradata_size = 0 ;
  av_freep ( & par -> extradata ) ;
```

## [84] reveal_clean_17256_2220 | parseDiagnosticInfo (debian) | cat=infinite_loop_resource_exhaustion (CWE-835/400)
- **IDs**: `reveal:train:17256` -> `reveal:train:2220` | **sim**: 0.9083 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Tracks recursion depth via `opcua_nested_count` in `parseDiagnosticInfo` and returns early when `++opcua_nested_count > MAX_NESTING_DEPTH`, preventing stack exhaustion from deeply nested `DiagnosticInfo` packets.
```diff
--- reveal:train:17256
+++ reveal:train:2220
@@ -4,11 +4,18 @@
  ;
  gint iOffset = * pOffset ;
  guint8 EncodingMask ;
  proto_tree * subtree ;
  proto_item * ti ;
+ guint opcua_nested_count ;
  subtree = proto_tree_add_subtree_format ( tree , tvb , * pOffset , - 1 , ett_opcua_diagnosticinfo , & ti , "%s: DiagnosticInfo" , szFieldName ) ;
+ opcua_nested_count = GPOINTER_TO_UINT ( p_get_proto_data ( pinfo -> pool , pinfo , proto_opcua , 0 ) ) ;
+ if ( ++ opcua_nested_count > MAX_NESTING_DEPTH ) {
+ expert_add_info ( pinfo , ti , & ei_nesting_depth ) ;
+ return ;
+ }
+ p_add_proto_data ( pinfo -> pool , pinfo , proto_opcua , 0 , GUINT_TO_POINTER ( opcua_nested_count ) ) ;
  EncodingMask = tvb_get_guint8 ( tvb , iOffset ) ;
  proto_tree_add_bitmask ( subtree , tvb , iOffset , hf_opcua_diag_mask , ett_opcua_diagnosticinfo_encodingmask , diag_mask , ENC_LITTLE_ENDIAN ) ;
  iOffset ++ ;
  if ( EncodingMask & DIAGNOSTICINFO_ENCODINGMASK_SYMBOLICID_FLAG ) {
  parseInt32 ( subtree , tvb , pinfo , & iOffset , hf_opcua_diag_symbolicid ) ;
```

## [85] reveal_clean_17348_6044 | i_alloc_struct_array_immovable (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:17348` -> `reveal:train:6044` | **sim**: 0.8881 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Validates `(ulong) num_elements * pstype->ssize` via `alloc_array_check_size(..., &lsize)` and returns `NULL` on failure before calling `alloc_obj(..., lsize, ...)`, preventing integer-overflow-induced undersized allocations.
```diff
--- reveal:train:17348
+++ reveal:train:6044
@@ -1,9 +1,11 @@
 static void * i_alloc_struct_array_immovable ( gs_memory_t * mem , uint num_elements , gs_memory_type_ptr_t pstype , client_name_t cname ) {
  gs_ref_memory_t * const imem = ( gs_ref_memory_t * ) mem ;
  obj_header_t * obj ;
+ ulong lsize ;
  # ifdef MEMENTO if ( Memento_failThisEvent ( ) ) return NULL ;
  # endif ALLOC_CHECK_SIZE ( mem , pstype ) ;
- obj = alloc_obj ( imem , ( ulong ) num_elements * pstype -> ssize , pstype , ALLOC_IMMOVABLE | ALLOC_DIRECT , cname ) ;
+ if ( alloc_array_check_size ( num_elements , pstype -> ssize , & lsize ) == false ) return NULL ;
+ obj = alloc_obj ( imem , lsize , pstype , ALLOC_IMMOVABLE | ALLOC_DIRECT , cname ) ;
  if_debug7m ( 'A' , mem , "[a%d|+<.]%s %s*(%lu=%u*%u) = 0x%lx\n" , alloc_trace_space ( imem ) , client_name_string ( cname ) , struct_type_name_string ( pstype ) , ( ulong ) num_elements * pstype -> ssize , num_elements , pstype -> ssize , ( ulong ) obj ) ;
  return ( char * ) obj ;
  }
```

## [86] reveal_clean_17668_4980 | parseExtensionObject (debian) | cat=infinite_loop_resource_exhaustion (CWE-835/400)
- **IDs**: `reveal:train:17668` -> `reveal:train:4980` | **sim**: 0.8551 | **sig_changed**: False | **old_acc**: True (bounds_check)
- **Summary**: Increments and checks `opcua_nested_count > MAX_NESTING_DEPTH` in `parseExtensionObject`, returning early before `dispatchExtensionObjectType` can trigger unbounded recursive parsing and stack exhaustion.
```diff
--- reveal:train:17668
+++ reveal:train:4980
@@ -5,11 +5,18 @@
  gint iOffset = * pOffset ;
  guint8 EncodingMask ;
  guint32 TypeId ;
  proto_tree * extobj_tree ;
  proto_item * ti ;
+ guint opcua_nested_count ;
  extobj_tree = proto_tree_add_subtree_format ( tree , tvb , * pOffset , - 1 , ett_opcua_extensionobject , & ti , "%s: ExtensionObject" , szFieldName ) ;
+ opcua_nested_count = GPOINTER_TO_UINT ( p_get_proto_data ( pinfo -> pool , pinfo , proto_opcua , 0 ) ) ;
+ if ( ++ opcua_nested_count > MAX_NESTING_DEPTH ) {
+ expert_add_info ( pinfo , ti , & ei_nesting_depth ) ;
+ return ;
+ }
+ p_add_proto_data ( pinfo -> pool , pinfo , proto_opcua , 0 , GUINT_TO_POINTER ( opcua_nested_count ) ) ;
  TypeId = getExtensionObjectType ( tvb , & iOffset ) ;
  parseExpandedNodeId ( extobj_tree , tvb , pinfo , & iOffset , "TypeId" ) ;
  EncodingMask = tvb_get_guint8 ( tvb , iOffset ) ;
  proto_tree_add_bitmask ( extobj_tree , tvb , iOffset , hf_opcua_extobj_mask , ett_opcua_extensionobject_encodingmask , extobj_mask , ENC_LITTLE_ENDIAN ) ;
  iOffset ++ ;
```

## [87] reveal_clean_17834_14622 | DecodeAsn1DerSet (debian) | cat=integer_overflow_signedness (CWE-190/195/681)
- **IDs**: `reveal:train:17834` -> `reveal:train:14622` | **sim**: 0.9553 | **sig_changed**: False | **old_acc**: True (null_check)
- **Summary**: Adds `node->length < d_length` to catch `uint32_t` addition wraparound in `d_length + (d_ptr - buffer)` before `max_size` validation, and frees `node` when `DecodeAsn1DerGeneric` returns `NULL`.
```diff
--- reveal:train:17834
+++ reveal:train:14622
@@ -22,16 +22,20 @@
  SCFree ( node ) ;
  return NULL ;
  }
  }
  node -> length = d_length + ( d_ptr - buffer ) ;
- if ( node -> length > max_size ) {
+ if ( node -> length > max_size || node -> length < d_length ) {
  if ( errcode ) * errcode = ERR_DER_ELEMENT_SIZE_TOO_BIG ;
  SCFree ( node ) ;
  return NULL ;
  }
  seq_index = 0 ;
  el_max_size = max_size - ( d_ptr - buffer ) ;
  child = DecodeAsn1DerGeneric ( d_ptr , el_max_size , depth , seq_index , errcode ) ;
+ if ( child == NULL ) {
+ DerFree ( node ) ;
+ return NULL ;
+ }
  node -> data = child ;
  return ( Asn1Generic * ) node ;
  }
```
