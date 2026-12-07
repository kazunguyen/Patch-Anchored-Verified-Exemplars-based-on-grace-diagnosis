# ReVeal Stage 1 Candidates — Batch 05/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_3465_16091
- **IDs**: `reveal:train:3465` -> `reveal:train:16091` | **func**: `decode_frame` | **project**: `debian` | **sim**: 0.9432 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:3465
+++ reveal:train:16091
@@ -1,18 +1,16 @@
 static int decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
  int h , w ;
- AVFrame * pic = avctx -> coded_frame ;
+ AVFrame * pic = data ;
  const uint8_t * src = avpkt -> data ;
  uint8_t * Y1 , * Y2 , * U , * V ;
  int ret ;
- if ( pic -> data [ 0 ] ) avctx -> release_buffer ( avctx , pic ) ;
  if ( avpkt -> size < avctx -> width * avctx -> height * 3 / 2 + 16 ) {
  av_log ( avctx , AV_LOG_ERROR , "packet too small\n" ) ;
  return AVERROR_INVALIDDATA ;
  }
- pic -> reference = 0 ;
- if ( ( ret = ff_get_buffer ( avctx , pic ) ) < 0 ) return ret ;
+ if ( ( ret = ff_get_buffer ( avctx , pic , 0 ) ) < 0 ) return ret ;
  pic -> pict_type = AV_PICTURE_TYPE_I ;
  pic -> key_frame = 1 ;
  if ( AV_RL32 ( src ) != 0x01000002 ) {
  av_log_ask_for_sample ( avctx , "Unknown frame header %X\n" , AV_RL32 ( src ) ) ;
  return AVERROR_PATCHWELCOME ;
@@ -38,8 +36,7 @@
  Y2 += pic -> linesize [ 0 ] << 1 ;
  U += pic -> linesize [ 1 ] ;
  V += pic -> linesize [ 2 ] ;
  }
  * got_frame = 1 ;
- * ( AVFrame * ) data = * pic ;
  return avpkt -> size ;
  }
```

## reveal_clean_3474_2264
- **IDs**: `reveal:train:3474` -> `reveal:train:2264` | **func**: `ucnv_getNextUChar_UTF8` | **project**: `chrome` | **sim**: 0.9991 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static UChar32 ucnv_getNextUChar_UTF8 ( UConverterToUnicodeArgs * args , UErrorCode * err )`
- **after_sig**: `static UChar32 U_CALLCONV ucnv_getNextUChar_UTF8 ( UConverterToUnicodeArgs * args , UErrorCode * err )`
```diff
--- reveal:train:3474
+++ reveal:train:2264
@@ -1,6 +1,6 @@
-static UChar32 ucnv_getNextUChar_UTF8 ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
+static UChar32 U_CALLCONV ucnv_getNextUChar_UTF8 ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
  UConverter * cnv ;
  const uint8_t * sourceInitial ;
  const uint8_t * source ;
  uint16_t extraBytesToWrite ;
  uint8_t myByte ;
```

## reveal_clean_3479_15681
- **IDs**: `reveal:train:3479` -> `reveal:train:15681` | **func**: `set_and_cost_bmi_mvs` | **project**: `chrome` | **sim**: 0.9978 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:3479
+++ reveal:train:15681
@@ -1,7 +1,7 @@
 static int set_and_cost_bmi_mvs ( VP9_COMP * cpi , MACROBLOCKD * xd , int i , PREDICTION_MODE mode , int_mv this_mv [ 2 ] , int_mv frame_mv [ MB_MODE_COUNT ] [ MAX_REF_FRAMES ] , int_mv seg_mvs [ MAX_REF_FRAMES ] , int_mv * best_ref_mv [ 2 ] , const int * mvjcost , int * mvcost [ 2 ] ) {
- MODE_INFO * const mic = xd -> mi [ 0 ] ;
+ MODE_INFO * const mic = xd -> mi [ 0 ] . src_mi ;
  const MB_MODE_INFO * const mbmi = & mic -> mbmi ;
  int thismvcost = 0 ;
  int idx , idy ;
  const int num_4x4_blocks_wide = num_4x4_blocks_wide_lookup [ mbmi -> sb_type ] ;
  const int num_4x4_blocks_high = num_4x4_blocks_high_lookup [ mbmi -> sb_type ] ;
```

## reveal_clean_3496_13072
- **IDs**: `reveal:train:3496` -> `reveal:train:13072` | **func**: `rlvl_destroy` | **project**: `debian` | **sim**: 0.9545 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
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

## reveal_clean_3512_10695
- **IDs**: `reveal:train:3512` -> `reveal:train:10695` | **func**: `_HZReset` | **project**: `chrome` | **sim**: 0.9968 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _HZReset ( UConverter * cnv , UConverterResetChoice choice )`
- **after_sig**: `static void U_CALLCONV _HZReset ( UConverter * cnv , UConverterResetChoice choice )`
```diff
--- reveal:train:3512
+++ reveal:train:10695
@@ -1,6 +1,6 @@
-static void _HZReset ( UConverter * cnv , UConverterResetChoice choice ) {
+static void U_CALLCONV _HZReset ( UConverter * cnv , UConverterResetChoice choice ) {
  if ( choice <= UCNV_RESET_TO_UNICODE ) {
  cnv -> toUnicodeStatus = 0 ;
  cnv -> mode = 0 ;
  if ( cnv -> extraInfo != NULL ) {
  ( ( UConverterDataHZ * ) cnv -> extraInfo ) -> isStateDBCS = FALSE ;
```

## reveal_clean_3520_869
- **IDs**: `reveal:train:3520` -> `reveal:train:869` | **func**: `vp8_mbpost_proc_across_ip_c` | **project**: `chrome` | **sim**: 0.9897 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:3520
+++ reveal:train:869
@@ -8,13 +8,13 @@
  int sumsq = 0 ;
  int sum = 0 ;
  for ( i = - 8 ;
  i < 0 ;
  i ++ ) s [ i ] = s [ 0 ] ;
- for ( i = cols ;
- i < cols + 17 ;
- i ++ ) s [ i ] = s [ cols - 1 ] ;
+ for ( i = 0 ;
+ i < 17 ;
+ i ++ ) s [ i + cols ] = s [ cols - 1 ] ;
  for ( i = - 8 ;
  i <= 6 ;
  i ++ ) {
  sumsq += s [ i ] * s [ i ] ;
  sum += s [ i ] ;
```

## reveal_clean_3525_4881
- **IDs**: `reveal:train:3525` -> `reveal:train:4881` | **func**: `perform_motion_compensation` | **project**: `chrome` | **sim**: 0.9988 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:3525
+++ reveal:train:4881
@@ -1,11 +1,11 @@
 static VP9_DENOISER_DECISION perform_motion_compensation ( VP9_DENOISER * denoiser , MACROBLOCK * mb , BLOCK_SIZE bs , int increase_denoising , int mi_row , int mi_col , PICK_MODE_CONTEXT * ctx , int * motion_magnitude ) {
  int mv_col , mv_row ;
  int sse_diff = ctx -> zeromv_sse - ctx -> newmv_sse ;
  MV_REFERENCE_FRAME frame ;
  MACROBLOCKD * filter_mbd = & mb -> e_mbd ;
- MB_MODE_INFO * mbmi = & filter_mbd -> mi [ 0 ] -> mbmi ;
+ MB_MODE_INFO * mbmi = & filter_mbd -> mi [ 0 ] . src_mi -> mbmi ;
  MB_MODE_INFO saved_mbmi ;
  int i , j ;
  struct buf_2d saved_dst [ MAX_MB_PLANE ] ;
  struct buf_2d saved_pre [ MAX_MB_PLANE ] [ 2 ] ;
  saved_mbmi = * mbmi ;
```

## reveal_clean_3539_5223
- **IDs**: `reveal:train:3539` -> `reveal:train:5223` | **func**: `main` | **project**: `debian` | **sim**: 0.9953 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (statement_added)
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

## reveal_clean_3556_11511
- **IDs**: `reveal:train:3556` -> `reveal:train:11511` | **func**: `decode_frame` | **project**: `debian` | **sim**: 0.9731 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:3556
+++ reveal:train:11511
@@ -2,18 +2,15 @@
  const uint8_t * buf = avpkt -> data ;
  int buf_size = avpkt -> size ;
  C93DecoderContext * const c93 = avctx -> priv_data ;
  AVFrame * const newpic = & c93 -> pictures [ c93 -> currentpic ] ;
  AVFrame * const oldpic = & c93 -> pictures [ c93 -> currentpic ^ 1 ] ;
- AVFrame * picture = data ;
  GetByteContext gb ;
  uint8_t * out ;
  int stride , ret , i , x , y , b , bt = 0 ;
  c93 -> currentpic ^= 1 ;
- newpic -> reference = 1 ;
- newpic -> buffer_hints = FF_BUFFER_HINTS_VALID | FF_BUFFER_HINTS_PRESERVE | FF_BUFFER_HINTS_REUSABLE | FF_BUFFER_HINTS_READABLE ;
- if ( ( ret = avctx -> reget_buffer ( avctx , newpic ) ) < 0 ) {
+ if ( ( ret = ff_reget_buffer ( avctx , newpic ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "reget_buffer() failed\n" ) ;
  return ret ;
  }
  stride = newpic -> linesize [ 0 ] ;
  bytestream2_init ( & gb , buf , buf_size ) ;
@@ -105,9 +102,9 @@
  newpic -> palette_has_changed = 1 ;
  }
  else {
  if ( oldpic -> data [ 1 ] ) memcpy ( newpic -> data [ 1 ] , oldpic -> data [ 1 ] , 256 * 4 ) ;
  }
- * picture = * newpic ;
+ if ( ( ret = av_frame_ref ( data , newpic ) ) < 0 ) return ret ;
  * got_frame = 1 ;
  return buf_size ;
  }
```

## reveal_clean_3559_5865
- **IDs**: `reveal:train:3559` -> `reveal:train:5865` | **func**: `parse_keyblock_image` | **project**: `debian` | **sim**: 0.9523 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:3559
+++ reveal:train:5865
@@ -24,18 +24,13 @@
  if ( err ) {
  log_error ( "parse_keyblock_image: read error: %s\n" , gpg_strerror ( err ) ) ;
  err = gpg_error ( GPG_ERR_INV_KEYRING ) ;
  break ;
  }
- if ( pkt -> pkttype == PKT_COMPRESSED ) {
- log_error ( "skipped compressed packet in keybox blob\n" ) ;
- free_packet ( pkt ) ;
- init_packet ( pkt ) ;
- continue ;
- }
- if ( pkt -> pkttype == PKT_RING_TRUST ) {
- log_info ( "skipped ring trust packet in keybox blob\n" ) ;
+ switch ( pkt -> pkttype ) {
+ case PKT_PUBLIC_KEY : case PKT_PUBLIC_SUBKEY : case PKT_SECRET_KEY : case PKT_SECRET_SUBKEY : case PKT_USER_ID : case PKT_ATTRIBUTE : case PKT_SIGNATURE : break ;
+ default : log_error ( "skipped packet of type %d in keybox\n" , ( int ) pkt -> pkttype ) ;
  free_packet ( pkt ) ;
  init_packet ( pkt ) ;
  continue ;
  }
  if ( ! in_cert && pkt -> pkttype != PKT_PUBLIC_KEY ) {
```

## reveal_clean_3571_17005
- **IDs**: `reveal:train:3571` -> `reveal:train:17005` | **func**: `find_best_16x16_intra` | **project**: `chrome` | **sim**: 0.9955 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:3571
+++ reveal:train:17005
@@ -5,11 +5,11 @@
  unsigned int best_err = INT_MAX ;
  for ( mode = DC_PRED ;
  mode <= TM_PRED ;
  mode ++ ) {
  unsigned int err ;
- xd -> mi [ 0 ] -> mbmi . mode = mode ;
+ xd -> mi [ 0 ] . src_mi -> mbmi . mode = mode ;
  vp9_predict_intra_block ( xd , 0 , 2 , TX_16X16 , mode , x -> plane [ 0 ] . src . buf , x -> plane [ 0 ] . src . stride , xd -> plane [ 0 ] . dst . buf , xd -> plane [ 0 ] . dst . stride , 0 , 0 , 0 ) ;
  err = vp9_sad16x16 ( x -> plane [ 0 ] . src . buf , x -> plane [ 0 ] . src . stride , xd -> plane [ 0 ] . dst . buf , xd -> plane [ 0 ] . dst . stride ) ;
  if ( err < best_err ) {
  best_err = err ;
  best_mode = mode ;
```

## reveal_clean_3589_968
- **IDs**: `reveal:train:3589` -> `reveal:train:968` | **func**: `ff_h264_direct_ref_list_init` | **project**: `debian` | **sim**: 0.9911 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:3589
+++ reveal:train:968
@@ -1,18 +1,18 @@
 void ff_h264_direct_ref_list_init ( H264Context * const h ) {
  Picture * const ref1 = & h -> ref_list [ 1 ] [ 0 ] ;
  Picture * const cur = h -> cur_pic_ptr ;
  int list , j , field ;
  int sidx = ( h -> picture_structure & 1 ) ^ 1 ;
- int ref1sidx = ( ref1 -> f . reference & 1 ) ^ 1 ;
+ int ref1sidx = ( ref1 -> reference & 1 ) ^ 1 ;
  for ( list = 0 ;
  list < 2 ;
  list ++ ) {
  cur -> ref_count [ sidx ] [ list ] = h -> ref_count [ list ] ;
  for ( j = 0 ;
  j < h -> ref_count [ list ] ;
- j ++ ) cur -> ref_poc [ sidx ] [ list ] [ j ] = 4 * h -> ref_list [ list ] [ j ] . frame_num + ( h -> ref_list [ list ] [ j ] . f . reference & 3 ) ;
+ j ++ ) cur -> ref_poc [ sidx ] [ list ] [ j ] = 4 * h -> ref_list [ list ] [ j ] . frame_num + ( h -> ref_list [ list ] [ j ] . reference & 3 ) ;
  }
  if ( h -> picture_structure == PICT_FRAME ) {
  memcpy ( cur -> ref_count [ 1 ] , cur -> ref_count [ 0 ] , sizeof ( cur -> ref_count [ 0 ] ) ) ;
  memcpy ( cur -> ref_poc [ 1 ] , cur -> ref_poc [ 0 ] , sizeof ( cur -> ref_poc [ 0 ] ) ) ;
  }
@@ -22,12 +22,12 @@
  int cur_poc = h -> cur_pic_ptr -> poc ;
  int * col_poc = h -> ref_list [ 1 ] -> field_poc ;
  h -> col_parity = ( FFABS ( col_poc [ 0 ] - cur_poc ) >= FFABS ( col_poc [ 1 ] - cur_poc ) ) ;
  ref1sidx = sidx = h -> col_parity ;
  }
- else if ( ! ( h -> picture_structure & h -> ref_list [ 1 ] [ 0 ] . f . reference ) && ! h -> ref_list [ 1 ] [ 0 ] . mbaff ) {
- h -> col_fieldoff = 2 * h -> ref_list [ 1 ] [ 0 ] . f . reference - 3 ;
+ else if ( ! ( h -> picture_structure & h -> ref_list [ 1 ] [ 0 ] . reference ) && ! h -> ref_list [ 1 ] [ 0 ] . mbaff ) {
+ h -> col_fieldoff = 2 * h -> ref_list [ 1 ] [ 0 ] . reference - 3 ;
  }
  if ( h -> slice_type_nos != AV_PICTURE_TYPE_B || h -> direct_spatial_mv_pred ) return ;
  for ( list = 0 ;
  list < 2 ;
  list ++ ) {
```

## reveal_clean_3604_14952
- **IDs**: `reveal:train:3604` -> `reveal:train:14952` | **func**: `ieee80211_radiotap_iterator_init` | **project**: `debian` | **sim**: 0.989 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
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

## reveal_clean_3625_4371
- **IDs**: `reveal:train:3625` -> `reveal:train:4371` | **func**: `xsltEvalTemplateString` | **project**: `chrome` | **sim**: 0.9762 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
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

## reveal_clean_3627_5568
- **IDs**: `reveal:train:3627` -> `reveal:train:5568` | **func**: `PSCharStringToSplines` | **project**: `debian` | **sim**: 0.9986 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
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

## reveal_clean_3628_1962
- **IDs**: `reveal:train:3628` -> `reveal:train:1962` | **func**: `virLogOnceInit` | **project**: `debian` | **sim**: 0.9565 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:3628
+++ reveal:train:1962
@@ -3,8 +3,9 @@
  virLogLock ( ) ;
  virLogDefaultPriority = VIR_LOG_DEFAULT ;
  if ( VIR_ALLOC_QUIET ( virLogRegex ) >= 0 ) {
  if ( regcomp ( virLogRegex , VIR_LOG_REGEX , REG_EXTENDED ) != 0 ) VIR_FREE ( virLogRegex ) ;
  }
+ virLogHostname = virGetHostnameQuiet ( ) ;
  virLogUnlock ( ) ;
  return 0 ;
  }
```

## reveal_clean_3742_5323
- **IDs**: `reveal:train:3742` -> `reveal:train:5323` | **func**: `optimize_b` | **project**: `chrome` | **sim**: 0.9962 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:3742
+++ reveal:train:5323
@@ -29,12 +29,11 @@
  int pt ;
  int i ;
  int err_mult = plane_rd_mult [ type ] ;
  b = & mb -> block [ ib ] ;
  d = & mb -> e_mbd . block [ ib ] ;
- # if 0 vp8_strict_quantize_b ( b , d ) ;
- # endif dequant_ptr = d -> dequant ;
+ dequant_ptr = d -> dequant ;
  coeff_ptr = b -> coeff ;
  qcoeff_ptr = d -> qcoeff ;
  dqcoeff_ptr = d -> dqcoeff ;
  i0 = ! type ;
  eob = * d -> eob ;
```

## reveal_clean_3751_10852
- **IDs**: `reveal:train:3751` -> `reveal:train:10852` | **func**: `PyString_DecodeEscape` | **project**: `debian` | **sim**: 0.9852 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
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

## reveal_clean_3755_6735
- **IDs**: `reveal:train:3755` -> `reveal:train:6735` | **func**: `inverse_transform_block` | **project**: `chrome` | **sim**: 0.9971 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:3755
+++ reveal:train:6735
@@ -1,10 +1,10 @@
 static void inverse_transform_block ( MACROBLOCKD * xd , int plane , int block , TX_SIZE tx_size , uint8_t * dst , int stride , int eob ) {
  struct macroblockd_plane * const pd = & xd -> plane [ plane ] ;
  if ( eob > 0 ) {
  TX_TYPE tx_type = DCT_DCT ;
- int16_t * const dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
+ tran_low_t * const dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
  if ( xd -> lossless ) {
  tx_type = DCT_DCT ;
  vp9_iwht4x4_add ( dqcoeff , dst , stride , eob ) ;
  }
  else {
```

## reveal_clean_3758_6840
- **IDs**: `reveal:train:3758` -> `reveal:train:6840` | **func**: `T_UConverter_toUnicode_UTF32_BE_OFFSET_LOGIC` | **project**: `chrome` | **sim**: 0.9989 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void T_UConverter_toUnicode_UTF32_BE_OFFSET_LOGIC ( UConverterToUnicodeArgs * args , UErrorCode * err )`
- **after_sig**: `static void U_CALLCONV T_UConverter_toUnicode_UTF32_BE_OFFSET_LOGIC ( UConverterToUnicodeArgs * args , UErrorCode * err )`
```diff
--- reveal:train:3758
+++ reveal:train:6840
@@ -1,6 +1,6 @@
-static void T_UConverter_toUnicode_UTF32_BE_OFFSET_LOGIC ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
+static void U_CALLCONV T_UConverter_toUnicode_UTF32_BE_OFFSET_LOGIC ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
  const unsigned char * mySource = ( unsigned char * ) args -> source ;
  UChar * myTarget = args -> target ;
  int32_t * myOffsets = args -> offsets ;
  const unsigned char * sourceLimit = ( unsigned char * ) args -> sourceLimit ;
  const UChar * targetLimit = args -> targetLimit ;
```

## reveal_clean_3780_17561
- **IDs**: `reveal:train:3780` -> `reveal:train:17561` | **func**: `as_mysql_modify_job` | **project**: `debian` | **sim**: 0.9818 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:3780
+++ reveal:train:17561
@@ -21,15 +21,11 @@
  error ( "Cluster was not specified for job modification\n" ) ;
  return NULL ;
  }
  else if ( check_connection ( mysql_conn ) != SLURM_SUCCESS ) return NULL ;
  if ( job -> derived_ec != NO_VAL ) xstrfmtcat ( vals , ", derived_ec=%u" , job -> derived_ec ) ;
- if ( job -> derived_es ) {
- char * derived_es = slurm_add_slash_to_quotes ( job -> derived_es ) ;
- xstrfmtcat ( vals , ", derived_es='%s'" , derived_es ) ;
- xfree ( derived_es ) ;
- }
+ if ( job -> derived_es ) xstrfmtcat ( vals , ", derived_es='%s'" , job -> derived_es ) ;
  if ( ! vals ) {
  errno = SLURM_NO_CHANGE_IN_DATA ;
  error ( "No change specified for job modification" ) ;
  return NULL ;
  }
```

## reveal_clean_3792_13572
- **IDs**: `reveal:train:3792` -> `reveal:train:13572` | **func**: `steamdiscover_dissect_body_authrequest` | **project**: `debian` | **sim**: 0.9713 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:3792
+++ reveal:train:13572
@@ -5,12 +5,10 @@
  tvb , offset , bytes_left }
  ;
  protobuf_tag_t tag = {
  0 , 0 , 0 }
  ;
- wmem_allocator_t * strpool ;
- strpool = wmem_allocator_new ( WMEM_ALLOCATOR_SIMPLE ) ;
  guint8 * devicename ;
  while ( protobuf_iter_next ( & pb , & tag ) ) {
  switch ( tag . field_number ) {
  case STEAMDISCOVER_FN_AUTHREQUEST_DEVICETOKEN : STEAMDISCOVER_ENSURE_WIRETYPE ( PROTOBUF_WIRETYPE_LENGTHDELIMITED ) ;
  value = get_varint64 ( pb . tvb , pb . offset , pb . bytes_left , & len ) ;
@@ -18,11 +16,11 @@
  len += ( gint ) value ;
  break ;
  case STEAMDISCOVER_FN_AUTHREQUEST_DEVICENAME : STEAMDISCOVER_ENSURE_WIRETYPE ( PROTOBUF_WIRETYPE_LENGTHDELIMITED ) ;
  value = get_varint64 ( pb . tvb , pb . offset , pb . bytes_left , & len ) ;
  proto_tree_add_item ( tree , hf_steam_ihs_discovery_body_authrequest_devicename , pb . tvb , pb . offset + len , ( gint ) value , ENC_UTF_8 | ENC_NA ) ;
- devicename = tvb_get_string_enc ( strpool , pb . tvb , pb . offset + len , ( gint ) value , ENC_UTF_8 ) ;
+ devicename = tvb_get_string_enc ( wmem_packet_scope ( ) , pb . tvb , pb . offset + len , ( gint ) value , ENC_UTF_8 ) ;
  if ( devicename && strlen ( devicename ) ) {
  col_append_fstr ( pinfo -> cinfo , COL_INFO , " from %s" , devicename ) ;
  }
  len += ( gint ) value ;
  break ;
@@ -34,7 +32,6 @@
  default : len = protobuf_dissect_unknown_field ( & pb , & tag , pinfo , tree , NULL ) ;
  break ;
  }
  protobuf_seek_forward ( & pb , len ) ;
  }
- wmem_destroy_allocator ( strpool ) ;
  }
```

## reveal_clean_3803_14710
- **IDs**: `reveal:train:3803` -> `reveal:train:14710` | **func**: `data_destroy_arabic` | **project**: `chrome` | **sim**: 0.9841 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void data_destroy_arabic ( void * data )`
- **after_sig**: `void data_destroy_arabic ( void * data )`
```diff
--- reveal:train:3803
+++ reveal:train:14710
@@ -1,5 +1,5 @@
-static void data_destroy_arabic ( void * data ) {
+void data_destroy_arabic ( void * data ) {
  arabic_shape_plan_t * arabic_plan = ( arabic_shape_plan_t * ) data ;
  arabic_fallback_plan_destroy ( arabic_plan -> fallback_plan ) ;
  free ( data ) ;
  }
```

## reveal_clean_3930_882
- **IDs**: `reveal:train:3930` -> `reveal:train:882` | **func**: `ilbc_decode_frame` | **project**: `debian` | **sim**: 0.994 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:3930
+++ reveal:train:882
@@ -7,11 +7,11 @@
  if ( s -> decoder . no_of_bytes > buf_size ) {
  av_log ( avctx , AV_LOG_ERROR , "iLBC frame too short (%u, should be %u)\n" , buf_size , s -> decoder . no_of_bytes ) ;
  return AVERROR_INVALIDDATA ;
  }
  frame -> nb_samples = s -> decoder . blockl ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  WebRtcIlbcfix_DecodeImpl ( ( WebRtc_Word16 * ) frame -> data [ 0 ] , ( const WebRtc_UWord16 * ) buf , & s -> decoder , 1 ) ;
  * got_frame_ptr = 1 ;
```

## reveal_clean_3937_14813
- **IDs**: `reveal:train:3937` -> `reveal:train:14813` | **func**: `ipvideo_decode_block_opcode_0xB_16` | **project**: `debian` | **sim**: 0.9747 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0xB_16 ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0xB_16 ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:3937
+++ reveal:train:14813
@@ -1,6 +1,6 @@
-static int ipvideo_decode_block_opcode_0xB_16 ( IpvideoContext * s ) {
+static int ipvideo_decode_block_opcode_0xB_16 ( IpvideoContext * s , AVFrame * frame ) {
  int x , y ;
  uint16_t * pixel_ptr = ( uint16_t * ) s -> pixel_ptr ;
  for ( y = 0 ;
  y < 8 ;
  y ++ ) {
```

## reveal_clean_3947_9685
- **IDs**: `reveal:train:3947` -> `reveal:train:9685` | **func**: `virLogHostnameString` | **project**: `debian` | **sim**: 0.883 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:3947
+++ reveal:train:9685
@@ -1,14 +1,11 @@
 static int virLogHostnameString ( char * * rawmsg , char * * msg ) {
- char * hostname = virGetHostnameQuiet ( ) ;
  char * hoststr ;
- if ( ! hostname ) return - 1 ;
- if ( virAsprintfQuiet ( & hoststr , "hostname: %s" , hostname ) < 0 ) {
- VIR_FREE ( hostname ) ;
+ if ( ! virLogHostname ) return - 1 ;
+ if ( virAsprintfQuiet ( & hoststr , "hostname: %s" , virLogHostname ) < 0 ) {
  return - 1 ;
  }
- VIR_FREE ( hostname ) ;
  if ( virLogFormatString ( msg , 0 , NULL , VIR_LOG_INFO , hoststr ) < 0 ) {
  VIR_FREE ( hoststr ) ;
  return - 1 ;
  }
  * rawmsg = hoststr ;
```

## reveal_clean_3968_13723
- **IDs**: `reveal:train:3968` -> `reveal:train:13723` | **func**: `sipr_decode_frame` | **project**: `debian` | **sim**: 0.9961 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:3968
+++ reveal:train:13723
@@ -12,11 +12,11 @@
  if ( avpkt -> size < ( mode_par -> bits_per_frame >> 3 ) ) {
  av_log ( avctx , AV_LOG_ERROR , "Error processing packet: packet size (%d) too small\n" , avpkt -> size ) ;
  return - 1 ;
  }
  frame -> nb_samples = mode_par -> frames_per_packet * subframe_size * mode_par -> subframe_count ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  samples = ( float * ) frame -> data [ 0 ] ;
  init_get_bits ( & gb , buf , mode_par -> bits_per_frame ) ;
```

## reveal_clean_3974_11142
- **IDs**: `reveal:train:3974` -> `reveal:train:11142` | **func**: `rawv6_rcv_skb` | **project**: `debian` | **sim**: 0.9873 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:3974
+++ reveal:train:11142
@@ -2,11 +2,11 @@
  if ( ( raw6_sk ( sk ) -> checksum || sk -> sk_filter ) && skb_checksum_complete ( skb ) ) {
  atomic_inc ( & sk -> sk_drops ) ;
  kfree_skb ( skb ) ;
  return NET_RX_DROP ;
  }
- if ( sock_queue_rcv_skb ( sk , skb ) < 0 ) {
+ if ( ip_queue_rcv_skb ( sk , skb ) < 0 ) {
  kfree_skb ( skb ) ;
  return NET_RX_DROP ;
  }
  return 0 ;
  }
```

## reveal_clean_3975_899
- **IDs**: `reveal:train:3975` -> `reveal:train:899` | **func**: `rb_dlhandle_sym` | **project**: `debian` | **sim**: 0.9976 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_target_changed)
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

## reveal_clean_4032_7666
- **IDs**: `reveal:train:4032` -> `reveal:train:7666` | **func**: `mp_decode_frame` | **project**: `debian` | **sim**: 0.9369 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:4032
+++ reveal:train:7666
@@ -1,16 +1,14 @@
 static int mp_decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
  const uint8_t * buf = avpkt -> data ;
  int buf_size = avpkt -> size ;
  MotionPixelsContext * mp = avctx -> priv_data ;
  GetBitContext gb ;
- int i , count1 , count2 , sz ;
- mp -> frame . reference = 1 ;
- mp -> frame . buffer_hints = FF_BUFFER_HINTS_VALID | FF_BUFFER_HINTS_PRESERVE | FF_BUFFER_HINTS_REUSABLE ;
- if ( avctx -> reget_buffer ( avctx , & mp -> frame ) ) {
+ int i , count1 , count2 , sz , ret ;
+ if ( ( ret = ff_reget_buffer ( avctx , & mp -> frame ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "reget_buffer() failed\n" ) ;
- return - 1 ;
+ return ret ;
  }
  av_fast_malloc ( & mp -> bswapbuf , & mp -> bswapbuf_size , buf_size + FF_INPUT_BUFFER_PADDING_SIZE ) ;
  if ( ! mp -> bswapbuf ) return AVERROR ( ENOMEM ) ;
  mp -> dsp . bswap_buf ( ( uint32_t * ) mp -> bswapbuf , ( const uint32_t * ) buf , buf_size / 4 ) ;
  if ( buf_size & 3 ) memcpy ( mp -> bswapbuf + ( buf_size & ~ 3 ) , buf + ( buf_size & ~ 3 ) , buf_size & 3 ) ;
@@ -37,9 +35,9 @@
  if ( sz == 0 ) goto end ;
  if ( mp -> max_codes_bits <= 0 ) goto end ;
  if ( init_vlc ( & mp -> vlc , mp -> max_codes_bits , mp -> codes_count , & mp -> codes [ 0 ] . size , sizeof ( HuffCode ) , 1 , & mp -> codes [ 0 ] . code , sizeof ( HuffCode ) , 4 , 0 ) ) goto end ;
  mp_decode_frame_helper ( mp , & gb ) ;
  ff_free_vlc ( & mp -> vlc ) ;
- end : * got_frame = 1 ;
- * ( AVFrame * ) data = mp -> frame ;
+ end : if ( ( ret = av_frame_ref ( data , & mp -> frame ) ) < 0 ) return ret ;
+ * got_frame = 1 ;
  return buf_size ;
  }
```

## reveal_clean_4037_1268
- **IDs**: `reveal:train:4037` -> `reveal:train:1268` | **func**: `ff_generate_sliding_window_mmcos` | **project**: `debian` | **sim**: 0.9959 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:4037
+++ reveal:train:1268
@@ -1,10 +1,10 @@
 int ff_generate_sliding_window_mmcos ( H264Context * h , int first_slice ) {
  MMCO mmco_temp [ MAX_MMCO_COUNT ] , * mmco = first_slice ? h -> mmco : mmco_temp ;
  int mmco_index = 0 , i ;
  assert ( h -> long_ref_count + h -> short_ref_count <= h -> sps . ref_frame_count ) ;
- if ( h -> short_ref_count && h -> long_ref_count + h -> short_ref_count == h -> sps . ref_frame_count && ! ( FIELD_PICTURE && ! h -> first_field && h -> cur_pic_ptr -> f . reference ) ) {
+ if ( h -> short_ref_count && h -> long_ref_count + h -> short_ref_count == h -> sps . ref_frame_count && ! ( FIELD_PICTURE && ! h -> first_field && h -> cur_pic_ptr -> reference ) ) {
  mmco [ 0 ] . opcode = MMCO_SHORT2UNUSED ;
  mmco [ 0 ] . short_pic_num = h -> short_ref [ h -> short_ref_count - 1 ] -> frame_num ;
  mmco_index = 1 ;
  if ( FIELD_PICTURE ) {
  mmco [ 0 ] . short_pic_num *= 2 ;
```

## reveal_clean_4055_6980
- **IDs**: `reveal:train:4055` -> `reveal:train:6980` | **func**: `wmv2_pred_motion` | **project**: `debian` | **sim**: 0.9881 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:4055
+++ reveal:train:6980
@@ -2,14 +2,14 @@
  MpegEncContext * const s = & w -> s ;
  int xy , wrap , diff , type ;
  int16_t * A , * B , * C , * mot_val ;
  wrap = s -> b8_stride ;
  xy = s -> block_index [ 0 ] ;
- mot_val = s -> current_picture . f . motion_val [ 0 ] [ xy ] ;
- A = s -> current_picture . f . motion_val [ 0 ] [ xy - 1 ] ;
- B = s -> current_picture . f . motion_val [ 0 ] [ xy - wrap ] ;
- C = s -> current_picture . f . motion_val [ 0 ] [ xy + 2 - wrap ] ;
+ mot_val = s -> current_picture . motion_val [ 0 ] [ xy ] ;
+ A = s -> current_picture . motion_val [ 0 ] [ xy - 1 ] ;
+ B = s -> current_picture . motion_val [ 0 ] [ xy - wrap ] ;
+ C = s -> current_picture . motion_val [ 0 ] [ xy + 2 - wrap ] ;
  if ( s -> mb_x && ! s -> first_slice_line && ! s -> mspel && w -> top_left_mv_flag ) diff = FFMAX ( FFABS ( A [ 0 ] - B [ 0 ] ) , FFABS ( A [ 1 ] - B [ 1 ] ) ) ;
  else diff = 0 ;
  if ( diff >= 8 ) type = get_bits1 ( & s -> gb ) ;
  else type = 2 ;
  if ( type == 0 ) {
```

## reveal_clean_4112_4415
- **IDs**: `reveal:train:4112` -> `reveal:train:4415` | **func**: `preprocess_text_hangul` | **project**: `chrome` | **sim**: 0.9907 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:4112
+++ reveal:train:4415
@@ -13,12 +13,12 @@
  if ( ! is_zero_width_char ( font , u ) ) {
  hb_glyph_info_t * info = buffer -> out_info ;
  hb_glyph_info_t tone = info [ end ] ;
  memmove ( & info [ start + 1 ] , & info [ start ] , ( end - start ) * sizeof ( hb_glyph_info_t ) ) ;
  info [ start ] = tone ;
+ buffer -> merge_out_clusters ( start , end + 1 ) ;
  }
- buffer -> merge_out_clusters ( start , end + 1 ) ;
  }
  else {
  if ( font -> has_glyph ( 0x25CCu ) ) {
  hb_codepoint_t chars [ 2 ] ;
  if ( ! is_zero_width_char ( font , u ) ) {
@@ -67,11 +67,11 @@
  buffer -> cur ( ) . hangul_shaping_feature ( ) = TJMO ;
  buffer -> next_glyph ( ) ;
  end = start + 3 ;
  }
  else end = start + 2 ;
- buffer -> merge_out_clusters ( start , end ) ;
+ if ( buffer -> cluster_level == HB_BUFFER_CLUSTER_LEVEL_MONOTONE_GRAPHEMES ) buffer -> merge_out_clusters ( start , end ) ;
  continue ;
  }
  }
  else if ( isCombinedS ( u ) ) {
  hb_codepoint_t s = u ;
@@ -106,11 +106,11 @@
  end = start + s_len ;
  unsigned int i = start ;
  info [ i ++ ] . hangul_shaping_feature ( ) = LJMO ;
  info [ i ++ ] . hangul_shaping_feature ( ) = VJMO ;
  if ( i < end ) info [ i ++ ] . hangul_shaping_feature ( ) = TJMO ;
- buffer -> merge_out_clusters ( start , end ) ;
+ if ( buffer -> cluster_level == HB_BUFFER_CLUSTER_LEVEL_MONOTONE_GRAPHEMES ) buffer -> merge_out_clusters ( start , end ) ;
  continue ;
  }
  }
  if ( has_glyph ) {
  end = start + 1 ;
```

## reveal_clean_4129_7979
- **IDs**: `reveal:train:4129` -> `reveal:train:7979` | **func**: `CONCAT` | **project**: `debian` | **sim**: 0.9863 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:4129
+++ reveal:train:7979
@@ -1,9 +1,9 @@
 enum nss_status CONCAT ( _nss_files_set , ENTNAME ) ( int stayopen ) {
  enum nss_status status ;
  __libc_lock_lock ( lock ) ;
- status = internal_setent ( stayopen ) ;
+ status = internal_setent ( 1 ) ;
  if ( status == NSS_STATUS_SUCCESS && fgetpos ( stream , & position ) < 0 ) {
  fclose ( stream ) ;
  stream = NULL ;
  status = NSS_STATUS_UNAVAIL ;
  }
```

## reveal_clean_4135_8357
- **IDs**: `reveal:train:4135` -> `reveal:train:8357` | **func**: `single_motion_search` | **project**: `chrome` | **sim**: 0.9988 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:4135
+++ reveal:train:8357
@@ -1,9 +1,9 @@
 static void single_motion_search ( VP9_COMP * cpi , MACROBLOCK * x , BLOCK_SIZE bsize , int mi_row , int mi_col , int_mv * tmp_mv , int * rate_mv ) {
  MACROBLOCKD * xd = & x -> e_mbd ;
  const VP9_COMMON * cm = & cpi -> common ;
- MB_MODE_INFO * mbmi = & xd -> mi [ 0 ] -> mbmi ;
+ MB_MODE_INFO * mbmi = & xd -> mi [ 0 ] . src_mi -> mbmi ;
  struct buf_2d backup_yv12 [ MAX_MB_PLANE ] = {
  {
  0 , 0 }
  }
  ;
```
