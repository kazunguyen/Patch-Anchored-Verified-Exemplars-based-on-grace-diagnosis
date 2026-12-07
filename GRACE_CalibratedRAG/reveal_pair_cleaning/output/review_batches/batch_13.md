# ReVeal Stage 1 Candidates — Batch 13/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_9826_12334
- **IDs**: `reveal:train:9826` -> `reveal:train:12334` | **func**: `dissect_pcp_message` | **project**: `debian` | **sim**: 0.9952 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:9826
+++ reveal:train:12334
@@ -9,11 +9,11 @@
  col_set_str ( pinfo -> cinfo , COL_PROTOCOL , "PCP" ) ;
  col_clear ( pinfo -> cinfo , COL_INFO ) ;
  conversation = find_or_create_conversation ( pinfo ) ;
  pcp_conv_info = ( pcp_conv_info_t * ) conversation_get_proto_data ( conversation , proto_pcp ) ;
  if ( pcp_conv_info == NULL ) {
- pcp_conv_info = ( pcp_conv_info_t * ) g_malloc ( sizeof ( pcp_conv_info_t ) ) ;
+ pcp_conv_info = ( pcp_conv_info_t * ) wmem_alloc ( wmem_file_scope ( ) , sizeof ( pcp_conv_info_t ) ) ;
  conversation_add_proto_data ( conversation , proto_pcp , pcp_conv_info ) ;
  pcp_conv_info -> pmid_name_candidates = wmem_array_new ( wmem_file_scope ( ) , sizeof ( guint8 * ) ) ;
  pcp_conv_info -> pmid_to_name = wmem_map_new ( wmem_file_scope ( ) , g_direct_hash , g_direct_equal ) ;
  pcp_conv_info -> last_pmns_names_frame = 0 ;
  pcp_conv_info -> last_processed_pmns_names_frame = 0 ;
```

## reveal_clean_9838_5661
- **IDs**: `reveal:train:9838` -> `reveal:train:5661` | **func**: `rfc2047_decode_word` | **project**: `debian` | **sim**: 0.9665 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (call_added)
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

## reveal_clean_9854_14354
- **IDs**: `reveal:train:9854` -> `reveal:train:14354` | **func**: `virtio_net_receive` | **project**: `debian` | **sim**: 0.9958 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:9854
+++ reveal:train:14354
@@ -30,11 +30,11 @@
  if ( i == 0 ) {
  if ( n -> mergeable_rx_bufs ) mhdr = ( struct virtio_net_hdr_mrg_rxbuf * ) sg [ 0 ] . iov_base ;
  offset += receive_header ( n , sg , elem . in_num , buf + offset , size - offset , guest_hdr_len ) ;
  total += guest_hdr_len ;
  }
- len = iov_from_buf ( sg , elem . in_num , buf + offset , 0 , size - offset ) ;
+ len = iov_from_buf ( sg , elem . in_num , 0 , buf + offset , size - offset ) ;
  total += len ;
  offset += len ;
  if ( ! n -> mergeable_rx_bufs && offset < size ) {
  # if 0 error_report ( "virtio-net truncated non-mergeable packet: " "i %zd mergeable %d offset %zd, size %zd, " "guest hdr len %zd, host hdr len %zd" , i , n -> mergeable_rx_bufs , offset , size , guest_hdr_len , host_hdr_len ) ;
  # endif return size ;
```

## reveal_clean_9867_2210
- **IDs**: `reveal:train:9867` -> `reveal:train:2210` | **func**: `u_printf_uchar_handler` | **project**: `chrome` | **sim**: 0.9645 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:9867
+++ reveal:train:2210
@@ -1,6 +1,7 @@
 static int32_t u_printf_uchar_handler ( const u_printf_stream_handler * handler , void * context , ULocaleBundle * formatBundle , const u_printf_spec_info * info , const ufmt_args * args ) {
+ ( void ) formatBundle ;
  int32_t written = 0 ;
  UChar arg = ( UChar ) ( args [ 0 ] . int64Value ) ;
  written = handler -> pad_and_justify ( context , info , & arg , 1 ) ;
  return written ;
  }
```

## reveal_clean_9874_8398
- **IDs**: `reveal:train:9874` -> `reveal:train:8398` | **func**: `png_set_PLTE` | **project**: `debian` | **sim**: 0.99 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:9874
+++ reveal:train:8398
@@ -1,10 +1,10 @@
 void PNGAPI png_set_PLTE ( png_structp png_ptr , png_infop info_ptr , png_colorp palette , int num_palette ) {
  png_uint_32 max_palette_length ;
  png_debug1 ( 1 , "in %s storage function" , "PLTE" ) ;
  if ( png_ptr == NULL || info_ptr == NULL ) return ;
- max_palette_length = ( png_ptr -> color_type == PNG_COLOR_TYPE_PALETTE ) ? ( 1 << png_ptr -> bit_depth ) : PNG_MAX_PALETTE_LENGTH ;
+ max_palette_length = ( info_ptr -> color_type == PNG_COLOR_TYPE_PALETTE ) ? ( 1 << info_ptr -> bit_depth ) : PNG_MAX_PALETTE_LENGTH ;
  if ( num_palette < 0 || num_palette > ( int ) max_palette_length ) {
  if ( info_ptr -> color_type == PNG_COLOR_TYPE_PALETTE ) png_error ( png_ptr , "Invalid palette length" ) ;
  else {
  png_warning ( png_ptr , "Invalid palette length" ) ;
  return ;
```

## reveal_clean_9895_11571
- **IDs**: `reveal:train:9895` -> `reveal:train:11571` | **func**: `vp9_vaq_frame_setup` | **project**: `chrome` | **sim**: 0.9821 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:9895
+++ reveal:train:11571
@@ -1,9 +1,9 @@
 void vp9_vaq_frame_setup ( VP9_COMP * cpi ) {
  VP9_COMMON * cm = & cpi -> common ;
  struct segmentation * seg = & cm -> seg ;
- const double base_q = vp9_convert_qindex_to_q ( cm -> base_qindex ) ;
+ const double base_q = vp9_convert_qindex_to_q ( cm -> base_qindex , cm -> bit_depth ) ;
  const int base_rdmult = vp9_compute_rd_mult ( cpi , cm -> base_qindex + cm -> y_dc_delta_q ) ;
  int i ;
  if ( cm -> frame_type == KEY_FRAME || cpi -> refresh_alt_ref_frame || ( cpi -> refresh_golden_frame && ! cpi -> rc . is_src_frame_alt_ref ) ) {
  vp9_enable_segmentation ( seg ) ;
  vp9_clearall_segfeatures ( seg ) ;
@@ -15,11 +15,11 @@
  int qindex_delta , segment_rdmult ;
  if ( Q_RATIO ( i ) == 1 ) {
  RDMULT_RATIO ( i ) = 1 ;
  continue ;
  }
- qindex_delta = vp9_compute_qdelta ( & cpi -> rc , base_q , base_q * Q_RATIO ( i ) ) ;
+ qindex_delta = vp9_compute_qdelta ( & cpi -> rc , base_q , base_q * Q_RATIO ( i ) , cm -> bit_depth ) ;
  vp9_set_segdata ( seg , SEGMENT_ID ( i ) , SEG_LVL_ALT_Q , qindex_delta ) ;
  vp9_enable_segfeature ( seg , SEGMENT_ID ( i ) , SEG_LVL_ALT_Q ) ;
  segment_rdmult = vp9_compute_rd_mult ( cpi , cm -> base_qindex + qindex_delta + cm -> y_dc_delta_q ) ;
  RDMULT_RATIO ( i ) = ( double ) segment_rdmult / base_rdmult ;
  }
```

## reveal_clean_9900_3063
- **IDs**: `reveal:train:9900` -> `reveal:train:3063` | **func**: `libgsm_decode_frame` | **project**: `debian` | **sim**: 0.9948 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:9900
+++ reveal:train:3063
@@ -8,11 +8,11 @@
  if ( buf_size < avctx -> block_align ) {
  av_log ( avctx , AV_LOG_ERROR , "Packet is too small\n" ) ;
  return AVERROR_INVALIDDATA ;
  }
  frame -> nb_samples = avctx -> frame_size ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  samples = ( int16_t * ) frame -> data [ 0 ] ;
  for ( i = 0 ;
```

## reveal_clean_9922_5108
- **IDs**: `reveal:train:9922` -> `reveal:train:5108` | **func**: `dissect_sep` | **project**: `debian` | **sim**: 0.9873 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:9922
+++ reveal:train:5108
@@ -41,17 +41,15 @@
  key [ 4 ] . key = & seid ;
  key [ 5 ] . length = 1 ;
  key [ 5 ] . key = & frame_number ;
  key [ 6 ] . length = 0 ;
  key [ 6 ] . key = NULL ;
- sep_data = wmem_new ( wmem_file_scope ( ) , sep_entry_t ) ;
+ sep_data = wmem_new0 ( wmem_file_scope ( ) , sep_entry_t ) ;
  sep_data -> seid = seid ;
  sep_data -> type = type ;
  sep_data -> media_type = media_type ;
- sep_data -> int_seid = 0 ;
  sep_data -> codec = - 1 ;
- sep_data -> content_protection_type = 0 ;
  if ( in_use ) {
  sep_data -> state = SEP_STATE_IN_USE ;
  }
  else {
  sep_data -> state = SEP_STATE_FREE ;
```

## reveal_clean_9928_11009
- **IDs**: `reveal:train:9928` -> `reveal:train:11009` | **func**: `uwsgi_php_init` | **project**: `debian` | **sim**: 0.9531 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:9928
+++ reveal:train:11009
@@ -21,10 +21,12 @@
  uphp . docroot = uwsgi_expand_path ( uphp . docroot , strlen ( uphp . docroot ) , NULL ) ;
  if ( ! uphp . docroot ) {
  uwsgi_log ( "unable to set php docroot to %s\n" , orig_docroot ) ;
  exit ( 1 ) ;
  }
+ uwsgi_log ( "PHP document root set to %s\n" , uphp . docroot ) ;
+ uphp . docroot_len = strlen ( uphp . docroot ) ;
  }
  if ( uphp . sapi_name ) {
  uwsgi_sapi_module . name = uphp . sapi_name ;
  }
  uwsgi_sapi_module . startup ( & uwsgi_sapi_module ) ;
```

## reveal_clean_9943_9878
- **IDs**: `reveal:train:9943` -> `reveal:train:9878` | **func**: `dissect_h225_Alerting_UUIE` | **project**: `debian` | **sim**: 0.918 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (constant_changed)
```diff
--- reveal:train:9943
+++ reveal:train:9878
@@ -2,10 +2,14 @@
   h225_packet_info * h225_pi ;
  offset = dissect_per_sequence ( tvb , offset , actx , tree , hf_index , ett_h225_Alerting_UUIE , Alerting_UUIE_sequence ) ;
   h225_pi = ( h225_packet_info * ) p_get_proto_data ( wmem_packet_scope ( ) , actx -> pinfo , proto_h225 , 0 ) ;
  if ( h225_pi != NULL ) {
  h225_pi -> cs_type = H225_ALERTING ;
- if ( contains_faststart == TRUE ) g_snprintf ( h225_pi -> frame_label , 50 , "%s OLC (%s)" , val_to_str ( h225_pi -> cs_type , T_h323_message_body_vals , "<unknown>" ) , h225_pi -> frame_label ) ;
+ if ( contains_faststart ) {
+ char temp [ 50 ] ;
+ g_snprintf ( temp , 50 , "%s OLC (%s)" , val_to_str ( h225_pi -> cs_type , T_h323_message_body_vals , "<unknown>" ) , h225_pi -> frame_label ) ;
+ g_strlcpy ( h225_pi -> frame_label , temp , 50 ) ;
+ }
  else g_snprintf ( h225_pi -> frame_label , 50 , "%s" , val_to_str ( h225_pi -> cs_type , T_h323_message_body_vals , "<unknown>" ) ) ;
  }
  return offset ;
  }
```

## reveal_clean_10010_4334
- **IDs**: `reveal:train:10010` -> `reveal:train:4334` | **func**: `vmmouse_set_data` | **project**: `debian` | **sim**: 0.9255 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:10010
+++ reveal:train:4334
@@ -1,7 +1,8 @@
 void vmmouse_set_data ( const uint32_t * data ) {
- CPUX86State * env = cpu_single_env ;
+ X86CPU * cpu = X86_CPU ( current_cpu ) ;
+ CPUX86State * env = & cpu -> env ;
  env -> regs [ R_EAX ] = data [ 0 ] ;
  env -> regs [ R_EBX ] = data [ 1 ] ;
  env -> regs [ R_ECX ] = data [ 2 ] ;
  env -> regs [ R_EDX ] = data [ 3 ] ;
  env -> regs [ R_ESI ] = data [ 4 ] ;
```

## reveal_clean_10082_5577
- **IDs**: `reveal:train:10082` -> `reveal:train:5577` | **func**: `mi_sort_index` | **project**: `debian` | **sim**: 0.9927 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (call_added)
- **before_sig**: `int mi_sort_index ( MI_CHECK * param , register MI_INFO * info , char * name )`
- **after_sig**: `int mi_sort_index ( MI_CHECK * param , register MI_INFO * info , char * name , my_bool no_copy_stat )`
```diff
--- reveal:train:10082
+++ reveal:train:5577
@@ -1,6 +1,6 @@
-int mi_sort_index ( MI_CHECK * param , register MI_INFO * info , char * name ) {
+int mi_sort_index ( MI_CHECK * param , register MI_INFO * info , char * name , my_bool no_copy_stat ) {
  reg2 uint key ;
  reg1 MI_KEYDEF * keyinfo ;
  File new_file ;
  my_off_t index_pos [ HA_MAX_POSSIBLE_KEY ] ;
  uint r_locks , w_locks ;
@@ -38,11 +38,11 @@
  share -> r_locks = share -> w_locks = share -> tot_locks = 0 ;
  ( void ) _mi_writeinfo ( info , WRITEINFO_UPDATE_KEYFILE ) ;
  ( void ) mysql_file_close ( share -> kfile , MYF ( MY_WME ) ) ;
  share -> kfile = - 1 ;
  ( void ) mysql_file_close ( new_file , MYF ( MY_WME ) ) ;
- if ( change_to_newfile ( share -> index_file_name , MI_NAME_IEXT , INDEX_TMP_EXT , MYF ( 0 ) ) || mi_open_keyfile ( share ) ) goto err2 ;
+ if ( change_to_newfile ( share -> index_file_name , MI_NAME_IEXT , INDEX_TMP_EXT , no_copy_stat ? MYF ( MY_REDEL_NO_COPY_STAT ) : MYF ( 0 ) ) || mi_open_keyfile ( share ) ) goto err2 ;
  info -> lock_type = F_UNLCK ;
  _mi_readinfo ( info , F_WRLCK , 0 ) ;
  info -> lock_type = old_lock ;
  share -> r_locks = r_locks ;
  share -> w_locks = w_locks ;
```

## reveal_clean_10086_12939
- **IDs**: `reveal:train:10086` -> `reveal:train:12939` | **func**: `show_object` | **project**: `debian` | **sim**: 0.8667 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `static void show_object ( struct object * obj , const struct name_path * path , const char * component , void * cb_data )`
- **after_sig**: `static void show_object ( struct object * obj , const char * name , void * cb_data )`
```diff
--- reveal:train:10086
+++ reveal:train:12939
@@ -1,6 +1,6 @@
-static void show_object ( struct object * obj , const struct name_path * path , const char * component , void * cb_data ) {
+static void show_object ( struct object * obj , const char * name , void * cb_data ) {
  struct rev_list_info * info = cb_data ;
- finish_object ( obj , path , component , cb_data ) ;
+ finish_object ( obj , name , cb_data ) ;
  if ( info -> flags & REV_LIST_QUIET ) return ;
- show_object_with_name ( stdout , obj , path , component ) ;
+ show_object_with_name ( stdout , obj , name ) ;
  }
```

## reveal_clean_10093_8447
- **IDs**: `reveal:train:10093` -> `reveal:train:8447` | **func**: `jbig2_decode_halftone_region` | **project**: `debian` | **sim**: 0.9951 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (integer_type)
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

## reveal_clean_10143_16540
- **IDs**: `reveal:train:10143` -> `reveal:train:16540` | **func**: `flac_decode_frame` | **project**: `debian` | **sim**: 0.9972 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:10143
+++ reveal:train:16540
@@ -22,11 +22,11 @@
  av_log ( s -> avctx , AV_LOG_ERROR , "decode_frame() failed\n" ) ;
  return - 1 ;
  }
  bytes_read = ( get_bits_count ( & s -> gb ) + 7 ) / 8 ;
  frame -> nb_samples = s -> blocksize ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  s -> dsp . decorrelate [ s -> ch_mode ] ( frame -> data , s -> decoded , s -> channels , s -> blocksize , s -> sample_shift ) ;
  if ( bytes_read > buf_size ) {
```

## reveal_clean_10154_17270
- **IDs**: `reveal:train:10154` -> `reveal:train:17270` | **func**: `Curl_http` | **project**: `debian` | **sim**: 0.9998 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:10154
+++ reveal:train:17270
@@ -298,11 +298,11 @@
  if ( result ) break ;
  count ++ ;
  }
  co = co -> next ;
  }
- Curl_cookie_freelist ( store , FALSE ) ;
+ Curl_cookie_freelist ( store ) ;
  }
  if ( addcookies && ! result ) {
  if ( ! count ) result = Curl_add_bufferf ( req_buffer , "Cookie: " ) ;
  if ( ! result ) {
  result = Curl_add_bufferf ( req_buffer , "%s%s" , count ? ";
```

## reveal_clean_10181_10684
- **IDs**: `reveal:train:10181` -> `reveal:train:10684` | **func**: `jpc_qmfb_split_colgrp` | **project**: `debian` | **sim**: 0.9844 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (argument_changed)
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

## reveal_clean_10182_4865
- **IDs**: `reveal:train:10182` -> `reveal:train:4865` | **func**: `_HZClose` | **project**: `chrome` | **sim**: 0.9916 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _HZClose ( UConverter * cnv )`
- **after_sig**: `static void U_CALLCONV _HZClose ( UConverter * cnv )`
```diff
--- reveal:train:10182
+++ reveal:train:4865
@@ -1,6 +1,6 @@
-static void _HZClose ( UConverter * cnv ) {
+static void U_CALLCONV _HZClose ( UConverter * cnv ) {
  if ( cnv -> extraInfo != NULL ) {
  ucnv_close ( ( ( UConverterDataHZ * ) ( cnv -> extraInfo ) ) -> gbConverter ) ;
  if ( ! cnv -> isExtraLocal ) {
  uprv_free ( cnv -> extraInfo ) ;
  }
```

## reveal_clean_10234_3121
- **IDs**: `reveal:train:10234` -> `reveal:train:3121` | **func**: `addFile` | **project**: `chrome` | **sim**: 0.9959 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:10234
+++ reveal:train:3121
@@ -2,11 +2,11 @@
  char * s ;
  uint32_t length ;
  char * fullPath = NULL ;
  if ( fileCount == fileMax ) {
  fileMax += CHUNK_FILE_COUNT ;
- files = uprv_realloc ( files , fileMax * sizeof ( files [ 0 ] ) ) ;
+ files = ( File * ) uprv_realloc ( files , fileMax * sizeof ( files [ 0 ] ) ) ;
  if ( files == NULL ) {
  fprintf ( stderr , "pkgdata/gencmn: Could not allocate %u bytes for %d files\n" , ( unsigned int ) ( fileMax * sizeof ( files [ 0 ] ) ) , fileCount ) ;
  exit ( U_MEMORY_ALLOCATION_ERROR ) ;
  }
  }
```

## reveal_clean_10273_13068
- **IDs**: `reveal:train:10273` -> `reveal:train:13068` | **func**: `atrac1_decode_frame` | **project**: `debian` | **sim**: 0.9961 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:10273
+++ reveal:train:13068
@@ -8,11 +8,11 @@
  if ( buf_size < 212 * avctx -> channels ) {
  av_log ( avctx , AV_LOG_ERROR , "Not enough data to decode!\n" ) ;
  return AVERROR_INVALIDDATA ;
  }
  frame -> nb_samples = AT1_SU_SAMPLES ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  for ( ch = 0 ;
  ch < avctx -> channels ;
```

## reveal_clean_10302_4000
- **IDs**: `reveal:train:10302` -> `reveal:train:4000` | **func**: `_UTF7GetName` | **project**: `chrome` | **sim**: 0.9855 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static const char * _UTF7GetName ( const UConverter * cnv )`
- **after_sig**: `static const char * U_CALLCONV _UTF7GetName ( const UConverter * cnv )`
```diff
--- reveal:train:10302
+++ reveal:train:4000
@@ -1,6 +1,6 @@
-static const char * _UTF7GetName ( const UConverter * cnv ) {
+static const char * U_CALLCONV _UTF7GetName ( const UConverter * cnv ) {
  switch ( cnv -> fromUnicodeStatus >> 28 ) {
  case 1 : return "UTF-7,version=1" ;
  default : return "UTF-7" ;
  }
  }
```

## reveal_clean_10308_4622
- **IDs**: `reveal:train:10308` -> `reveal:train:4622` | **func**: `update_stats` | **project**: `chrome` | **sim**: 0.9958 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:10308
+++ reveal:train:4622
@@ -1,8 +1,8 @@
 static void update_stats ( VP9_COMMON * cm , const MACROBLOCK * x ) {
  const MACROBLOCKD * const xd = & x -> e_mbd ;
- const MODE_INFO * const mi = xd -> mi [ 0 ] ;
+ const MODE_INFO * const mi = xd -> mi [ 0 ] . src_mi ;
  const MB_MODE_INFO * const mbmi = & mi -> mbmi ;
  if ( ! frame_is_intra_only ( cm ) ) {
  const int seg_ref_active = vp9_segfeature_active ( & cm -> seg , mbmi -> segment_id , SEG_LVL_REF_FRAME ) ;
  if ( ! seg_ref_active ) {
  FRAME_COUNTS * const counts = & cm -> counts ;
```

## reveal_clean_10362_5474
- **IDs**: `reveal:train:10362` -> `reveal:train:5474` | **func**: `show_object` | **project**: `debian` | **sim**: 0.9184 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `static void show_object ( struct object * object , const struct name_path * path , const char * last , void * data )`
- **after_sig**: `static void show_object ( struct object * object , const char * name , void * data )`
```diff
--- reveal:train:10362
+++ reveal:train:5474
@@ -1,5 +1,5 @@
-static void show_object ( struct object * object , const struct name_path * path , const char * last , void * data ) {
+static void show_object ( struct object * object , const char * name , void * data ) {
  struct bitmap * base = data ;
  bitmap_set ( base , find_object_pos ( object -> oid . hash ) ) ;
  mark_as_seen ( object ) ;
  }
```

## reveal_clean_10389_12823
- **IDs**: `reveal:train:10389` -> `reveal:train:12823` | **func**: `_appendPrivateuseToLanguageTag` | **project**: `chrome` | **sim**: 0.9955 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:10389
+++ reveal:train:12823
@@ -1,6 +1,7 @@
 static int32_t _appendPrivateuseToLanguageTag ( const char * localeID , char * appendAt , int32_t capacity , UBool strict , UBool hadPosix , UErrorCode * status ) {
+ ( void ) hadPosix ;
  char buf [ ULOC_FULLNAME_CAPACITY ] ;
  char tmpAppend [ ULOC_FULLNAME_CAPACITY ] ;
  UErrorCode tmpStatus = U_ZERO_ERROR ;
  int32_t len , i ;
  int32_t reslen = 0 ;
```

## reveal_clean_10399_14900
- **IDs**: `reveal:train:10399` -> `reveal:train:14900` | **func**: `get_value` | **project**: `debian` | **sim**: 0.9959 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (null_check)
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

## reveal_clean_10445_16747
- **IDs**: `reveal:train:10445` -> `reveal:train:16747` | **func**: `_SCSUSafeClone` | **project**: `chrome` | **sim**: 0.9958 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static UConverter * _SCSUSafeClone ( const UConverter * cnv , void * stackBuffer , int32_t * pBufferSize , UErrorCode * status )`
- **after_sig**: `static UConverter * U_CALLCONV _SCSUSafeClone ( const UConverter * cnv , void * stackBuffer , int32_t * pBufferSize , UErrorCode * status )`
```diff
--- reveal:train:10445
+++ reveal:train:16747
@@ -1,6 +1,6 @@
-static UConverter * _SCSUSafeClone ( const UConverter * cnv , void * stackBuffer , int32_t * pBufferSize , UErrorCode * status ) {
+static UConverter * U_CALLCONV _SCSUSafeClone ( const UConverter * cnv , void * stackBuffer , int32_t * pBufferSize , UErrorCode * status ) {
  struct cloneSCSUStruct * localClone ;
  int32_t bufferSizeNeeded = sizeof ( struct cloneSCSUStruct ) ;
  if ( U_FAILURE ( * status ) ) {
  return 0 ;
  }
```

## reveal_clean_10459_2605
- **IDs**: `reveal:train:10459` -> `reveal:train:2605` | **func**: `linux_udev_stop_event_monitor` | **project**: `chrome` | **sim**: 0.9783 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:10459
+++ reveal:train:2605
@@ -7,14 +7,14 @@
  r = usbi_write ( udev_control_pipe [ 1 ] , & dummy , sizeof ( dummy ) ) ;
  if ( r <= 0 ) {
  usbi_warn ( NULL , "udev control pipe signal failed" ) ;
  }
  pthread_join ( linux_event_thread , NULL ) ;
- udev_monitor_unref ( udev_monitor ) ;
+ device : : udev_monitor_unref ( udev_monitor ) ;
  udev_monitor = NULL ;
  udev_monitor_fd = - 1 ;
- udev_unref ( udev_ctx ) ;
+ device : : udev_unref ( udev_ctx ) ;
  udev_ctx = NULL ;
  close ( udev_control_pipe [ 0 ] ) ;
  close ( udev_control_pipe [ 1 ] ) ;
  udev_control_pipe [ 0 ] = - 1 ;
  udev_control_pipe [ 1 ] = - 1 ;
```

## reveal_clean_10483_17838
- **IDs**: `reveal:train:10483` -> `reveal:train:17838` | **func**: `s390_virtio_register` | **project**: `debian` | **sim**: 0.9615 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:10483
+++ reveal:train:17838
@@ -1,5 +1,5 @@
 static void s390_virtio_register ( void ) {
- s390_virtio_bus_register_withprop ( & s390_virtio_console ) ;
+ s390_virtio_bus_register_withprop ( & s390_virtio_serial ) ;
  s390_virtio_bus_register_withprop ( & s390_virtio_blk ) ;
  s390_virtio_bus_register_withprop ( & s390_virtio_net ) ;
  }
```

## reveal_clean_10491_8766
- **IDs**: `reveal:train:10491` -> `reveal:train:8766` | **func**: `steamdiscover_dissect_body_status` | **project**: `debian` | **sim**: 0.9912 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:10491
+++ reveal:train:8766
@@ -9,13 +9,11 @@
  tvb , 0 , 0 }
  ;
  protobuf_tag_t tag = {
  0 , 0 , 0 }
  ;
- wmem_allocator_t * strpool ;
  guint8 * hostname ;
- strpool = wmem_allocator_new ( WMEM_ALLOCATOR_SIMPLE ) ;
  nstime_t timestamp ;
  proto_tree * user_tree ;
  proto_item * user_it ;
  while ( protobuf_iter_next ( & pb , & tag ) ) {
  switch ( tag . field_number ) {
@@ -32,11 +30,11 @@
  proto_tree_add_uint ( tree , hf_steam_ihs_discovery_body_status_connectport , pb . tvb , pb . offset , len , ( guint32 ) value ) ;
  break ;
  case STEAMDISCOVER_FN_STATUS_HOSTNAME : STEAMDISCOVER_ENSURE_WIRETYPE ( PROTOBUF_WIRETYPE_LENGTHDELIMITED ) ;
  value = get_varint64 ( pb . tvb , pb . offset , pb . bytes_left , & len ) ;
  proto_tree_add_item ( tree , hf_steam_ihs_discovery_body_status_hostname , pb . tvb , pb . offset + len , ( gint ) value , ENC_UTF_8 | ENC_NA ) ;
- hostname = tvb_get_string_enc ( strpool , pb . tvb , pb . offset + len , ( gint ) value , ENC_UTF_8 ) ;
+ hostname = tvb_get_string_enc ( wmem_packet_scope ( ) , pb . tvb , pb . offset + len , ( gint ) value , ENC_UTF_8 ) ;
  if ( hostname && strlen ( hostname ) ) {
  col_add_fstr ( pinfo -> cinfo , COL_INFO , "%s from %s" , hf_steam_ihs_discovery_header_msgtype_strings [ STEAMDISCOVER_MSGTYPE_CLIENTBROADCASTMSGSTATUS ] . strptr , hostname ) ;
  }
  len += ( gint ) value ;
  break ;
@@ -102,7 +100,6 @@
  default : len = protobuf_dissect_unknown_field ( & pb , & tag , pinfo , tree , NULL ) ;
  break ;
  }
  protobuf_seek_forward ( & pb , len ) ;
  }
- wmem_destroy_allocator ( strpool ) ;
  }
```

## reveal_clean_10492_13892
- **IDs**: `reveal:train:10492` -> `reveal:train:13892` | **func**: `idct4` | **project**: `chrome` | **sim**: 0.9789 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (variable_changed)
- **before_sig**: `static void idct4 ( const int16_t * input , int16_t * output )`
- **after_sig**: `static void idct4 ( const tran_low_t * input , tran_low_t * output )`
```diff
--- reveal:train:10492
+++ reveal:train:13892
@@ -1,8 +1,8 @@
-static void idct4 ( const int16_t * input , int16_t * output ) {
- int16_t step [ 4 ] ;
- int temp1 , temp2 ;
+static void idct4 ( const tran_low_t * input , tran_low_t * output ) {
+ tran_low_t step [ 4 ] ;
+ tran_high_t temp1 , temp2 ;
  temp1 = ( input [ 0 ] + input [ 2 ] ) * cospi_16_64 ;
  temp2 = ( input [ 0 ] - input [ 2 ] ) * cospi_16_64 ;
  step [ 0 ] = dct_const_round_shift ( temp1 ) ;
  step [ 1 ] = dct_const_round_shift ( temp2 ) ;
  temp1 = input [ 1 ] * cospi_24_64 - input [ 3 ] * cospi_8_64 ;
```

## reveal_clean_10543_15897
- **IDs**: `reveal:train:10543` -> `reveal:train:15897` | **func**: `_LMBCSOpenWorker` | **project**: `chrome` | **sim**: 0.9462 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:10543
+++ reveal:train:15897
@@ -1,12 +1,11 @@
 static void _LMBCSOpenWorker ( UConverter * _this , UConverterLoadArgs * pArgs , UErrorCode * err , ulmbcs_byte_t OptGroup ) {
- UConverterDataLMBCS * extraInfo = _this -> extraInfo = ( UConverterDataLMBCS * ) uprv_malloc ( sizeof ( UConverterDataLMBCS ) ) ;
+ UConverterDataLMBCS * extraInfo = ( UConverterDataLMBCS * ) uprv_malloc ( sizeof ( UConverterDataLMBCS ) ) ;
+ _this -> extraInfo = extraInfo ;
  if ( extraInfo != NULL ) {
  UConverterNamePieces stackPieces ;
- UConverterLoadArgs stackArgs = {
- ( int32_t ) sizeof ( UConverterLoadArgs ) }
- ;
+ UConverterLoadArgs stackArgs = UCNV_LOAD_ARGS_INITIALIZER ;
  ulmbcs_byte_t i ;
  uprv_memset ( extraInfo , 0 , sizeof ( UConverterDataLMBCS ) ) ;
  stackArgs . onlyTestIsLoadable = pArgs -> onlyTestIsLoadable ;
  for ( i = 0 ;
  i <= ULMBCS_GRP_LAST && U_SUCCESS ( * err ) ;
```

## reveal_clean_10572_8126
- **IDs**: `reveal:train:10572` -> `reveal:train:8126` | **func**: `choose_tx_size_from_rd` | **project**: `chrome` | **sim**: 0.9988 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:10572
+++ reveal:train:8126
@@ -1,10 +1,10 @@
 static void choose_tx_size_from_rd ( VP9_COMP * cpi , MACROBLOCK * x , int * rate , int64_t * distortion , int * skip , int64_t * psse , int64_t tx_cache [ TX_MODES ] , int64_t ref_best_rd , BLOCK_SIZE bs ) {
  const TX_SIZE max_tx_size = max_txsize_lookup [ bs ] ;
  VP9_COMMON * const cm = & cpi -> common ;
  MACROBLOCKD * const xd = & x -> e_mbd ;
- MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] -> mbmi ;
+ MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] . src_mi -> mbmi ;
  vp9_prob skip_prob = vp9_get_skip_prob ( cm , xd ) ;
  int r [ TX_SIZES ] [ 2 ] , s [ TX_SIZES ] ;
  int64_t d [ TX_SIZES ] , sse [ TX_SIZES ] ;
  int64_t rd [ TX_SIZES ] [ 2 ] = {
  {
```

## reveal_clean_10616_8502
- **IDs**: `reveal:train:10616` -> `reveal:train:8502` | **func**: `vp9_get_switchable_rate` | **project**: `chrome` | **sim**: 0.9844 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:10616
+++ reveal:train:8502
@@ -1,6 +1,6 @@
 int vp9_get_switchable_rate ( const VP9_COMP * cpi ) {
  const MACROBLOCKD * const xd = & cpi -> mb . e_mbd ;
- const MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] -> mbmi ;
+ const MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] . src_mi -> mbmi ;
  const int ctx = vp9_get_pred_context_switchable_interp ( xd ) ;
  return SWITCHABLE_INTERP_RATE_FACTOR * cpi -> switchable_interp_costs [ ctx ] [ mbmi -> interp_filter ] ;
  }
```

## reveal_clean_10638_15116
- **IDs**: `reveal:train:10638` -> `reveal:train:15116` | **func**: `status_handler` | **project**: `debian` | **sim**: 0.9978 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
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

## reveal_clean_10655_4767
- **IDs**: `reveal:train:10655` -> `reveal:train:4767` | **func**: `dump_routines_for_db` | **project**: `debian` | **sim**: 0.998 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_added)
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
