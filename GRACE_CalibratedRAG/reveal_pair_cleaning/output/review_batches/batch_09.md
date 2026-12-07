# ReVeal Stage 1 Candidates — Batch 09/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_6596_10656
- **IDs**: `reveal:train:6596` -> `reveal:train:10656` | **func**: `proto_register_rtp` | **project**: `debian` | **sim**: 0.9987 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:6596
+++ reveal:train:10656
@@ -307,6 +307,7 @@
  prefs_register_bool_preference ( rtp_module , "heuristic_rtp" , "Try to decode RTP outside of conversations" , "If call control SIP/H323/RTSP/.. messages are missing in the trace, " "RTP isn't decoded without this" , & global_rtp_heur ) ;
  prefs_register_bool_preference ( rtp_module , "desegment_rtp_streams" , "Allow subdissector to reassemble RTP streams" , "Whether subdissector can request RTP streams to be reassembled" , & desegment_rtp ) ;
  prefs_register_enum_preference ( rtp_module , "version0_type" , "Treat RTP version 0 packets as" , "If an RTP version 0 packet is encountered, it can be treated as " "an invalid or ZRTP packet, a CLASSIC-STUN packet, or a T.38 packet" , & global_rtp_version0_type , rtp_version0_types , FALSE ) ;
  prefs_register_uint_preference ( rtp_module , "rfc2198_payload_type" , "Payload Type for RFC2198" , "Payload Type for RFC2198 Redundant Audio Data" , 10 , & rtp_rfc2198_pt ) ;
  register_init_routine ( rtp_fragment_init ) ;
- }
+ register_init_routine ( rtp_dyn_payloads_init ) ;
+ }
```

## reveal_clean_6606_13156
- **IDs**: `reveal:train:6606` -> `reveal:train:13156` | **func**: `choose_largest_tx_size` | **project**: `chrome` | **sim**: 0.9924 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:6606
+++ reveal:train:13156
@@ -1,9 +1,9 @@
 static void choose_largest_tx_size ( VP9_COMP * cpi , MACROBLOCK * x , int * rate , int64_t * distortion , int * skip , int64_t * sse , int64_t ref_best_rd , BLOCK_SIZE bs ) {
  const TX_SIZE max_tx_size = max_txsize_lookup [ bs ] ;
  VP9_COMMON * const cm = & cpi -> common ;
  const TX_SIZE largest_tx_size = tx_mode_to_biggest_tx_size [ cm -> tx_mode ] ;
  MACROBLOCKD * const xd = & x -> e_mbd ;
- MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] -> mbmi ;
+ MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] . src_mi -> mbmi ;
  mbmi -> tx_size = MIN ( max_tx_size , largest_tx_size ) ;
  txfm_rd_in_plane ( x , rate , distortion , skip , sse , ref_best_rd , 0 , bs , mbmi -> tx_size , cpi -> sf . use_fast_coef_costing ) ;
  }
```

## reveal_clean_6671_15755
- **IDs**: `reveal:train:6671` -> `reveal:train:15755` | **func**: `flic_decode_frame_15_16BPP` | **project**: `debian` | **sim**: 0.9794 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:6671
+++ reveal:train:15755
@@ -17,13 +17,11 @@
  int pixel_countdown ;
  unsigned char * pixels ;
  int pixel ;
  unsigned int pixel_limit ;
  bytestream2_init ( & g2 , buf , buf_size ) ;
- s -> frame . reference = 1 ;
- s -> frame . buffer_hints = FF_BUFFER_HINTS_VALID | FF_BUFFER_HINTS_PRESERVE | FF_BUFFER_HINTS_REUSABLE ;
- if ( ( ret = avctx -> reget_buffer ( avctx , & s -> frame ) ) < 0 ) {
+ if ( ( ret = ff_reget_buffer ( avctx , & s -> frame ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "reget_buffer() failed\n" ) ;
  return ret ;
  }
  pixels = s -> frame . data [ 0 ] ;
  pixel_limit = s -> avctx -> height * s -> frame . linesize [ 0 ] ;
@@ -193,9 +191,9 @@
  }
  frame_size -= chunk_size ;
  num_chunks -- ;
  }
  if ( ( bytestream2_get_bytes_left ( & g2 ) != 0 ) && ( bytestream2_get_bytes_left ( & g2 ) != 1 ) ) av_log ( avctx , AV_LOG_ERROR , "Processed FLI chunk where chunk size = %d " \ "and final chunk ptr = %d\n" , buf_size , bytestream2_tell ( & g2 ) ) ;
+ if ( ( ret = av_frame_ref ( data , & s -> frame ) ) < 0 ) return ret ;
  * got_frame = 1 ;
- * ( AVFrame * ) data = s -> frame ;
  return buf_size ;
  }
```

## reveal_clean_6677_349
- **IDs**: `reveal:train:6677` -> `reveal:train:349` | **func**: `zrsdparams` | **project**: `debian` | **sim**: 0.9268 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: True (bounds_check)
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

## reveal_clean_6689_14957
- **IDs**: `reveal:train:6689` -> `reveal:train:14957` | **func**: `SSL_state_string_long` | **project**: `debian` | **sim**: 0.9959 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:6689
+++ reveal:train:14957
@@ -17,10 +17,12 @@
  break ;
  case SSL_ST_BEFORE | SSL_ST_ACCEPT : str = "before/accept initialization" ;
  break ;
  case SSL_ST_OK | SSL_ST_ACCEPT : str = "ok/accept SSL initialization" ;
  break ;
+ case SSL_ST_ERR : str = "error" ;
+ break ;
  # ifndef OPENSSL_NO_SSL2 case SSL2_ST_CLIENT_START_ENCRYPTION : str = "SSLv2 client start encryption" ;
  break ;
  case SSL2_ST_SERVER_START_ENCRYPTION : str = "SSLv2 server start encryption" ;
  break ;
  case SSL2_ST_SEND_CLIENT_HELLO_A : str = "SSLv2 write client hello A" ;
```

## reveal_clean_6713_2731
- **IDs**: `reveal:train:6713` -> `reveal:train:2731` | **func**: `k12_seek_read` | **project**: `debian` | **sim**: 0.9641 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: True (cast_added)
```diff
--- reveal:train:6713
+++ reveal:train:2731
@@ -1,9 +1,10 @@
 static gboolean k12_seek_read ( wtap * wth , gint64 seek_off , struct wtap_pkthdr * phdr , Buffer * buf , int * err , gchar * * err_info ) {
  k12_t * k12 = ( k12_t * ) wth -> priv ;
  guint8 * buffer ;
  gint len ;
+ gboolean status ;
  K12_DBG ( 5 , ( "k12_seek_read: ENTER" ) ) ;
  if ( file_seek ( wth -> random_fh , seek_off , SEEK_SET , err ) == - 1 ) {
  K12_DBG ( 5 , ( "k12_seek_read: SEEK ERROR" ) ) ;
  return FALSE ;
  }
@@ -16,9 +17,9 @@
  K12_DBG ( 5 , ( "k12_seek_read: SHORT READ" ) ) ;
  * err = WTAP_ERR_SHORT_READ ;
  return FALSE ;
  }
  buffer = k12 -> rand_read_buff ;
- process_packet_data ( phdr , buf , buffer , len , k12 ) ;
+ status = process_packet_data ( phdr , buf , buffer , ( guint ) len , k12 , err , err_info ) ;
  K12_DBG ( 5 , ( "k12_seek_read: DONE OK" ) ) ;
- return TRUE ;
+ return status ;
  }
```

## reveal_clean_6726_17918
- **IDs**: `reveal:train:6726` -> `reveal:train:17918` | **func**: `cpu_halt_signal` | **project**: `debian` | **sim**: 0.8529 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:6726
+++ reveal:train:17918
@@ -1,5 +1,5 @@
 static void cpu_halt_signal ( void * opaque , int irq , int level ) {
- if ( level && cpu_single_env ) {
- cpu_interrupt ( CPU ( sparc_env_get_cpu ( cpu_single_env ) ) , CPU_INTERRUPT_HALT ) ;
+ if ( level && current_cpu ) {
+ cpu_interrupt ( current_cpu , CPU_INTERRUPT_HALT ) ;
  }
  }
```

## reveal_clean_6736_2160
- **IDs**: `reveal:train:6736` -> `reveal:train:2160` | **func**: `decode_cabac_field_decoding_flag` | **project**: `debian` | **sim**: 0.9891 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:6736
+++ reveal:train:2160
@@ -1,7 +1,7 @@
 static int decode_cabac_field_decoding_flag ( H264Context * h ) {
  const long mbb_xy = h -> mb_xy - 2L * h -> mb_stride ;
  unsigned long ctx = 0 ;
  ctx += h -> mb_field_decoding_flag & ! ! h -> mb_x ;
- ctx += ( h -> cur_pic . f . mb_type [ mbb_xy ] >> 7 ) & ( h -> slice_table [ mbb_xy ] == h -> slice_num ) ;
+ ctx += ( h -> cur_pic . mb_type [ mbb_xy ] >> 7 ) & ( h -> slice_table [ mbb_xy ] == h -> slice_num ) ;
  return get_cabac_noinline ( & h -> cabac , & ( h -> cabac_state + 70 ) [ ctx ] ) ;
  }
```

## reveal_clean_6842_9968
- **IDs**: `reveal:train:6842` -> `reveal:train:9968` | **func**: `mime_parser_parse` | **project**: `debian` | **sim**: 0.9942 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (condition_added)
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

## reveal_clean_6854_3595
- **IDs**: `reveal:train:6854` -> `reveal:train:3595` | **func**: `mi_repair` | **project**: `debian` | **sim**: 0.9862 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: True (bounds_check)
- **before_sig**: `int mi_repair ( MI_CHECK * param , register MI_INFO * info , char * name , int rep_quick )`
- **after_sig**: `int mi_repair ( MI_CHECK * param , register MI_INFO * info , char * name , int rep_quick , my_bool no_copy_stat )`
```diff
--- reveal:train:6854
+++ reveal:train:3595
@@ -1,6 +1,6 @@
-int mi_repair ( MI_CHECK * param , register MI_INFO * info , char * name , int rep_quick ) {
+int mi_repair ( MI_CHECK * param , register MI_INFO * info , char * name , int rep_quick , my_bool no_copy_stat ) {
  int error , got_error ;
  ha_rows start_records , new_header_length ;
  my_off_t del ;
  File new_file ;
  MYISAM_SHARE * share = info -> s ;
@@ -125,17 +125,20 @@
  }
  got_error = 0 ;
  if ( & share -> state . state != info -> state ) memcpy ( & share -> state . state , info -> state , sizeof ( * info -> state ) ) ;
  err : if ( ! got_error ) {
  if ( new_file >= 0 ) {
+ myf flags = 0 ;
+ if ( param -> testflag & T_BACKUP_DATA ) flags |= MY_REDEL_MAKE_BACKUP ;
+ if ( no_copy_stat ) flags |= MY_REDEL_NO_COPY_STAT ;
  mysql_file_close ( new_file , MYF ( 0 ) ) ;
  info -> dfile = new_file = - 1 ;
  if ( info -> s -> file_map ) {
  ( void ) my_munmap ( ( char * ) info -> s -> file_map , ( size_t ) info -> s -> mmaped_length ) ;
  info -> s -> file_map = NULL ;
  }
- if ( change_to_newfile ( share -> data_file_name , MI_NAME_DEXT , DATA_TMP_EXT , ( param -> testflag & T_BACKUP_DATA ? MYF ( MY_REDEL_MAKE_BACKUP ) : MYF ( 0 ) ) ) || mi_open_datafile ( info , share , name , - 1 ) ) got_error = 1 ;
+ if ( change_to_newfile ( share -> data_file_name , MI_NAME_DEXT , DATA_TMP_EXT , flags ) || mi_open_datafile ( info , share , name , - 1 ) ) got_error = 1 ;
  param -> retry_repair = 0 ;
  }
  }
  if ( got_error ) {
  if ( ! param -> error_printed ) mi_check_print_error ( param , "%d for record at pos %s" , my_errno , llstr ( sort_param . start_recpos , llbuff ) ) ;
```

## reveal_clean_6879_8094
- **IDs**: `reveal:train:6879` -> `reveal:train:8094` | **func**: `cState_space_set` | **project**: `debian` | **sim**: 0.9815 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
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

## reveal_clean_6969_17828
- **IDs**: `reveal:train:6969` -> `reveal:train:17828` | **func**: `cState_array_nl_set` | **project**: `debian` | **sim**: 0.9804 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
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

## reveal_clean_6978_16388
- **IDs**: `reveal:train:6978` -> `reveal:train:16388` | **func**: `mode` | **project**: `debian` | **sim**: 0.9979 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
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

## reveal_clean_6987_36
- **IDs**: `reveal:train:6987` -> `reveal:train:36` | **func**: `configure_static_seg_features` | **project**: `chrome` | **sim**: 0.9929 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:6987
+++ reveal:train:36
@@ -21,11 +21,11 @@
  vp9_clearall_segfeatures ( seg ) ;
  vp9_update_mbgraph_stats ( cpi ) ;
  if ( seg -> enabled ) {
  seg -> update_map = 1 ;
  seg -> update_data = 1 ;
- qi_delta = vp9_compute_qdelta ( rc , rc -> avg_q , rc -> avg_q * 0.875 ) ;
+ qi_delta = vp9_compute_qdelta ( rc , rc -> avg_q , rc -> avg_q * 0.875 , cm -> bit_depth ) ;
  vp9_set_segdata ( seg , 1 , SEG_LVL_ALT_Q , qi_delta - 2 ) ;
  vp9_set_segdata ( seg , 1 , SEG_LVL_ALT_LF , - 2 ) ;
  vp9_enable_segfeature ( seg , 1 , SEG_LVL_ALT_Q ) ;
  vp9_enable_segfeature ( seg , 1 , SEG_LVL_ALT_LF ) ;
  seg -> abs_delta = SEGMENT_DELTADATA ;
@@ -35,11 +35,11 @@
  if ( rc -> frames_since_golden == 0 ) {
  if ( rc -> source_alt_ref_active ) {
  seg -> update_map = 0 ;
  seg -> update_data = 1 ;
  seg -> abs_delta = SEGMENT_DELTADATA ;
- qi_delta = vp9_compute_qdelta ( rc , rc -> avg_q , rc -> avg_q * 1.125 ) ;
+ qi_delta = vp9_compute_qdelta ( rc , rc -> avg_q , rc -> avg_q * 1.125 , cm -> bit_depth ) ;
  vp9_set_segdata ( seg , 1 , SEG_LVL_ALT_Q , qi_delta + 2 ) ;
  vp9_enable_segfeature ( seg , 1 , SEG_LVL_ALT_Q ) ;
  vp9_set_segdata ( seg , 1 , SEG_LVL_ALT_LF , - 2 ) ;
  vp9_enable_segfeature ( seg , 1 , SEG_LVL_ALT_LF ) ;
  if ( high_q || ( cpi -> static_mb_pct == 100 ) ) {
```

## reveal_clean_6999_11734
- **IDs**: `reveal:train:6999` -> `reveal:train:11734` | **func**: `_enumPropertyStartsRange` | **project**: `chrome` | **sim**: 0.9038 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:6999
+++ reveal:train:11734
@@ -1,5 +1,7 @@
 static UBool U_CALLCONV _enumPropertyStartsRange ( const void * context , UChar32 start , UChar32 end , uint32_t value ) {
  const USetAdder * sa = ( const USetAdder * ) context ;
  sa -> add ( sa -> set , start ) ;
+ ( void ) end ;
+ ( void ) value ;
  return TRUE ;
  }
```

## reveal_clean_7011_5034
- **IDs**: `reveal:train:7011` -> `reveal:train:5034` | **func**: `main` | **project**: `debian` | **sim**: 0.9947 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:7011
+++ reveal:train:5034
@@ -4,11 +4,11 @@
  size_t len ;
  gpg_error_t err ;
  if ( argc == 2 && ! strcmp ( argv [ 1 ] , "--to-str" ) ) {
  fread ( inputbuf , 1 , sizeof inputbuf , stdin ) ;
  if ( ! feof ( stdin ) ) fail ( "read error or input too large" ) ;
- fail ( "no yet implemented" ) ;
+ fail ( "not yet implemented" ) ;
  }
  else if ( argc == 2 && ! strcmp ( argv [ 1 ] , "--to-der" ) ) {
  fread ( inputbuf , 1 , sizeof inputbuf , stdin ) ;
  if ( ! feof ( stdin ) ) fail ( "read error or input too large" ) ;
  err = ksba_dn_str2der ( inputbuf , & buf , & len ) ;
```

## reveal_clean_7029_17303
- **IDs**: `reveal:train:7029` -> `reveal:train:17303` | **func**: `dpcm_decode_frame` | **project**: `debian` | **sim**: 0.9989 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:7029
+++ reveal:train:17303
@@ -24,11 +24,11 @@
  if ( out <= 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "packet is too small\n" ) ;
  return AVERROR ( EINVAL ) ;
  }
  frame -> nb_samples = out / avctx -> channels ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  output_samples = ( int16_t * ) frame -> data [ 0 ] ;
  samples_end = output_samples + out ;
```

## reveal_clean_7050_10450
- **IDs**: `reveal:train:7050` -> `reveal:train:10450` | **func**: `mace_decode_frame` | **project**: `debian` | **sim**: 0.9972 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:7050
+++ reveal:train:10450
@@ -5,11 +5,11 @@
  int16_t * * samples ;
  MACEContext * ctx = avctx -> priv_data ;
  int i , j , k , l , ret ;
  int is_mace3 = ( avctx -> codec_id == AV_CODEC_ID_MACE3 ) ;
  frame -> nb_samples = 3 * ( buf_size << ( 1 - is_mace3 ) ) / avctx -> channels ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  samples = ( int16_t * * ) frame -> extended_data ;
  for ( i = 0 ;
```

## reveal_clean_7059_1573
- **IDs**: `reveal:train:7059` -> `reveal:train:1573` | **func**: `mpc8544_guts_read` | **project**: `debian` | **sim**: 0.9239 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:7059
+++ reveal:train:1573
@@ -1,8 +1,9 @@
 static uint64_t mpc8544_guts_read ( void * opaque , hwaddr addr , unsigned size ) {
  uint32_t value = 0 ;
- CPUPPCState * env = cpu_single_env ;
+ PowerPCCPU * cpu = POWERPC_CPU ( current_cpu ) ;
+ CPUPPCState * env = & cpu -> env ;
  addr &= MPC8544_GUTS_MMIO_SIZE - 1 ;
  switch ( addr ) {
  case MPC8544_GUTS_ADDR_PVR : value = env -> spr [ SPR_PVR ] ;
  break ;
  case MPC8544_GUTS_ADDR_SVR : value = env -> spr [ SPR_E500_SVR ] ;
```

## reveal_clean_7094_17067
- **IDs**: `reveal:train:7094` -> `reveal:train:17067` | **func**: `vp9_decoder_create` | **project**: `chrome` | **sim**: 0.9817 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:7094
+++ reveal:train:17067
@@ -7,10 +7,11 @@
  cm -> error . setjmp = 0 ;
  vp9_decoder_remove ( pbi ) ;
  return NULL ;
  }
  cm -> error . setjmp = 1 ;
+ pbi -> need_resync = 1 ;
  initialize_dec ( ) ;
  vpx_memset ( & cm -> ref_frame_map , - 1 , sizeof ( cm -> ref_frame_map ) ) ;
  cm -> current_video_frame = 0 ;
  pbi -> ready_for_new_data = 1 ;
  cm -> bit_depth = VPX_BITS_8 ;
```

## reveal_clean_7095_11371
- **IDs**: `reveal:train:7095` -> `reveal:train:11371` | **func**: `ff_MPV_common_defaults` | **project**: `debian` | **sim**: 0.9341 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_removed)
```diff
--- reveal:train:7095
+++ reveal:train:11371
@@ -8,9 +8,7 @@
  s -> picture_number = 0 ;
  s -> input_picture_number = 0 ;
  s -> picture_in_gop_number = 0 ;
  s -> f_code = 1 ;
  s -> b_code = 1 ;
- s -> picture_range_start = 0 ;
- s -> picture_range_end = MAX_PICTURE_COUNT ;
  s -> slice_context_count = 1 ;
  }
```

## reveal_clean_7118_3613
- **IDs**: `reveal:train:7118` -> `reveal:train:3613` | **func**: `ossl_cipher_init` | **project**: `debian` | **sim**: 0.9781 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:7118
+++ reveal:train:3613
@@ -26,7 +26,8 @@
  GetCipher ( self , ctx ) ;
  }
  if ( EVP_CipherInit_ex ( ctx , NULL , NULL , p_key , p_iv , mode ) != 1 ) {
  ossl_raise ( eCipherError , NULL ) ;
  }
+ if ( p_key ) rb_ivar_set ( self , id_key_set , Qtrue ) ;
  return self ;
  }
```

## reveal_clean_7169_9409
- **IDs**: `reveal:train:7169` -> `reveal:train:9409` | **func**: `mark_commit` | **project**: `debian` | **sim**: 0.9643 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:7169
+++ reveal:train:9409
@@ -1,3 +1,3 @@
 static void mark_commit ( struct commit * c , void * data ) {
- mark_object ( & c -> object , NULL , NULL , data ) ;
+ mark_object ( & c -> object , NULL , data ) ;
  }
```

## reveal_clean_7204_5640
- **IDs**: `reveal:train:7204` -> `reveal:train:5640` | **func**: `tcmpt_destroy` | **project**: `debian` | **sim**: 0.9118 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (statement_added)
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

## reveal_clean_7293_10284
- **IDs**: `reveal:train:7293` -> `reveal:train:10284` | **func**: `u_scanf_scientific_handler` | **project**: `chrome` | **sim**: 0.9872 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:7293
+++ reveal:train:10284
@@ -1,6 +1,8 @@
 static int32_t u_scanf_scientific_handler ( UFILE * input , u_scanf_spec_info * info , ufmt_args * args , const UChar * fmt , int32_t * fmtConsumed , int32_t * argConverted ) {
+ ( void ) fmt ;
+ ( void ) fmtConsumed ;
  int32_t len ;
  double num ;
  UNumberFormat * format ;
  int32_t parsePos = 0 ;
  int32_t skipped ;
```

## reveal_clean_7302_1206
- **IDs**: `reveal:train:7302` -> `reveal:train:1206` | **func**: `_UTF16LEReset` | **project**: `chrome` | **sim**: 0.9927 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _UTF16LEReset ( UConverter * cnv , UConverterResetChoice choice )`
- **after_sig**: `static void U_CALLCONV _UTF16LEReset ( UConverter * cnv , UConverterResetChoice choice )`
```diff
--- reveal:train:7302
+++ reveal:train:1206
@@ -1,6 +1,6 @@
-static void _UTF16LEReset ( UConverter * cnv , UConverterResetChoice choice ) {
+static void U_CALLCONV _UTF16LEReset ( UConverter * cnv , UConverterResetChoice choice ) {
  if ( choice <= UCNV_RESET_TO_UNICODE ) {
  if ( UCNV_GET_VERSION ( cnv ) == 0 ) {
  cnv -> mode = 8 ;
  }
  else {
```

## reveal_clean_7313_6551
- **IDs**: `reveal:train:7313` -> `reveal:train:6551` | **func**: `_HZOpen` | **project**: `chrome` | **sim**: 0.9964 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _HZOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * errorCode )`
- **after_sig**: `static void U_CALLCONV _HZOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * errorCode )`
```diff
--- reveal:train:7313
+++ reveal:train:6551
@@ -1,6 +1,6 @@
-static void _HZOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * errorCode ) {
+static void U_CALLCONV _HZOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * errorCode ) {
  UConverter * gbConverter ;
  if ( pArgs -> onlyTestIsLoadable ) {
  ucnv_canCreateConverter ( "GBK" , errorCode ) ;
  return ;
  }
```

## reveal_clean_7352_3463
- **IDs**: `reveal:train:7352` -> `reveal:train:3463` | **func**: `compareMappingsBytesFirst` | **project**: `chrome` | **sim**: 0.9933 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static int32_t compareMappingsBytesFirst ( const void * context , const void * left , const void * right )`
- **after_sig**: `static int32_t U_CALLCONV compareMappingsBytesFirst ( const void * context , const void * left , const void * right )`
```diff
--- reveal:train:7352
+++ reveal:train:3463
@@ -1,5 +1,5 @@
-static int32_t compareMappingsBytesFirst ( const void * context , const void * left , const void * right ) {
+static int32_t U_CALLCONV compareMappingsBytesFirst ( const void * context , const void * left , const void * right ) {
  UCMTable * table = ( UCMTable * ) context ;
  int32_t l = * ( const int32_t * ) left , r = * ( const int32_t * ) right ;
  return compareMappings ( table , table -> mappings + l , table , table -> mappings + r , FALSE ) ;
  }
```

## reveal_clean_7353_14118
- **IDs**: `reveal:train:7353` -> `reveal:train:14118` | **func**: `cState_indent_set` | **project**: `debian` | **sim**: 0.9815 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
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

## reveal_clean_7371_10201
- **IDs**: `reveal:train:7371` -> `reveal:train:10201` | **func**: `vp9_bigdia_search` | **project**: `chrome` | **sim**: 0.9986 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:7371
+++ reveal:train:10201
@@ -193,7 +193,7 @@
  , {
  - 1024 , 0 }
  }
  , }
  ;
- return vp9_pattern_search ( x , ref_mv , search_param , sad_per_bit , do_init_search , sad_list , vfp , use_mvcost , center_mv , best_mv , bigdia_num_candidates , bigdia_candidates ) ;
+ return vp9_pattern_search_sad ( x , ref_mv , search_param , sad_per_bit , do_init_search , sad_list , vfp , use_mvcost , center_mv , best_mv , bigdia_num_candidates , bigdia_candidates ) ;
  }
```

## reveal_clean_7384_8446
- **IDs**: `reveal:train:7384` -> `reveal:train:8446` | **func**: `nvic_writel` | **project**: `debian` | **sim**: 0.987 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:7384
+++ reveal:train:8446
@@ -1,6 +1,7 @@
 static void nvic_writel ( nvic_state * s , uint32_t offset , uint32_t value ) {
+ ARMCPU * cpu ;
  uint32_t oldval ;
  switch ( offset ) {
  case 0x10 : oldval = s -> systick . control ;
  s -> systick . control &= 0xfffffff8 ;
  s -> systick . control |= value & 7 ;
@@ -46,11 +47,12 @@
  else if ( value & ( 1 << 25 ) ) {
  s -> gic . irq_state [ ARMV7M_EXCP_SYSTICK ] . pending = 0 ;
  gic_update ( & s -> gic ) ;
  }
  break ;
- case 0xd08 : cpu_single_env -> v7m . vecbase = value & 0xffffff80 ;
+ case 0xd08 : cpu = ARM_CPU ( current_cpu ) ;
+ cpu -> env . v7m . vecbase = value & 0xffffff80 ;
  break ;
  case 0xd0c : if ( ( value >> 16 ) == 0x05fa ) {
  if ( value & 2 ) {
  qemu_log_mask ( LOG_UNIMP , "VECTCLRACTIVE unimplemented\n" ) ;
  }
```

## reveal_clean_7391_14932
- **IDs**: `reveal:train:7391` -> `reveal:train:14932` | **func**: `main` | **project**: `chrome` | **sim**: 0.9963 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:7391
+++ reveal:train:14932
@@ -1,9 +1,9 @@
 int main ( int argc , char * * argv ) {
  struct event evfifo ;
  # ifdef WIN32 HANDLE socket ;
- socket = CreateFile ( "test.txt" , GENERIC_READ , 0 , NULL , OPEN_EXISTING , FILE_ATTRIBUTE_NORMAL , NULL ) ;
+ socket = CreateFileA ( "test.txt" , GENERIC_READ , 0 , NULL , OPEN_EXISTING , FILE_ATTRIBUTE_NORMAL , NULL ) ;
  if ( socket == INVALID_HANDLE_VALUE ) return 1 ;
  # else struct stat st ;
  const char * fifo = "event.fifo" ;
  int socket ;
  if ( lstat ( fifo , & st ) == 0 ) {
```

## reveal_clean_7421_4702
- **IDs**: `reveal:train:7421` -> `reveal:train:4702` | **func**: `parse_CDbProp` | **project**: `debian` | **sim**: 0.9909 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int parse_CDbProp ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct GuidPropertySet * propset , const char * fmt , ... )`
- **after_sig**: `static int parse_CDbProp ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct GuidPropertySet * propset , const char * fm`
```diff
--- reveal:train:7421
+++ reveal:train:4702
@@ -1,6 +1,6 @@
-static int parse_CDbProp ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct GuidPropertySet * propset , const char * fmt , ... ) {
+static int parse_CDbProp ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct GuidPropertySet * propset , const char * fmt , ... ) {
  static const value_string EMPTY_VS [ ] = {
  {
  0 , NULL }
  }
  ;
@@ -25,11 +25,11 @@
  offset += 4 ;
  status = tvb_get_letohl ( tvb , offset ) ;
  proto_tree_add_uint ( tree , hf_mswsp_cdbprop_status , tvb , offset , 4 , status ) ;
  offset += 4 ;
  offset = parse_CDbColId ( tvb , offset , tree , pad_tree , "colid" ) ;
- offset = parse_CBaseStorageVariant ( tvb , offset , tree , pad_tree , & value , "vValue" ) ;
+ offset = parse_CBaseStorageVariant ( tvb , pinfo , offset , tree , pad_tree , & value , "vValue" ) ;
  str = str_CBaseStorageVariant ( & value , TRUE ) ;
  proto_item_append_text ( item , " %s" , str ) ;
  proto_item_set_end ( item , tvb , offset ) ;
  return offset ;
  }
```

## reveal_clean_7451_9784
- **IDs**: `reveal:train:7451` -> `reveal:train:9784` | **func**: `decode_13` | **project**: `debian` | **sim**: 0.9925 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int decode_13 ( AVCodecContext * avctx , DxaDecContext * c , uint8_t * dst , uint8_t * src , uint8_t * ref )`
- **after_sig**: `static int decode_13 ( AVCodecContext * avctx , DxaDecContext * c , uint8_t * dst , int stride , uint8_t * src , uint8_t * ref )`
```diff
--- reveal:train:7451
+++ reveal:train:9784
@@ -1,10 +1,9 @@
-static int decode_13 ( AVCodecContext * avctx , DxaDecContext * c , uint8_t * dst , uint8_t * src , uint8_t * ref ) {
+static int decode_13 ( AVCodecContext * avctx , DxaDecContext * c , uint8_t * dst , int stride , uint8_t * src , uint8_t * ref ) {
  uint8_t * code , * data , * mv , * msk , * tmp , * tmp2 ;
  int i , j , k ;
  int type , x , y , d , d2 ;
- int stride = c -> pic . linesize [ 0 ] ;
  uint32_t mask ;
  code = src + 12 ;
  data = code + ( ( avctx -> width * avctx -> height ) >> 4 ) ;
  mv = data + AV_RB32 ( src + 0 ) ;
  msk = mv + AV_RB32 ( src + 4 ) ;
```

## reveal_clean_7461_1961
- **IDs**: `reveal:train:7461` -> `reveal:train:1961` | **func**: `ff_vdpau_h264_picture_complete` | **project**: `debian` | **sim**: 0.9982 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:7461
+++ reveal:train:1961
@@ -2,11 +2,11 @@
  struct vdpau_render_state * render ;
  render = ( struct vdpau_render_state * ) h -> cur_pic_ptr -> f . data [ 0 ] ;
  assert ( render ) ;
  render -> info . h264 . slice_count = h -> slice_num ;
  if ( render -> info . h264 . slice_count < 1 ) return ;
- render -> info . h264 . is_reference = ( h -> cur_pic_ptr -> f . reference & 3 ) ? VDP_TRUE : VDP_FALSE ;
+ render -> info . h264 . is_reference = ( h -> cur_pic_ptr -> reference & 3 ) ? VDP_TRUE : VDP_FALSE ;
  render -> info . h264 . field_pic_flag = h -> picture_structure != PICT_FRAME ;
  render -> info . h264 . bottom_field_flag = h -> picture_structure == PICT_BOTTOM_FIELD ;
  render -> info . h264 . num_ref_frames = h -> sps . ref_frame_count ;
  render -> info . h264 . mb_adaptive_frame_field_flag = h -> sps . mb_aff && ! render -> info . h264 . field_pic_flag ;
  render -> info . h264 . constrained_intra_pred_flag = h -> pps . constrained_intra_pred ;
```
