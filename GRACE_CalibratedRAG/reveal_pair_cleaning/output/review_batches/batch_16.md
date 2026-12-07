# ReVeal Stage 1 Candidates — Batch 16/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_12285_7804
- **IDs**: `reveal:train:12285` -> `reveal:train:7804` | **func**: `vp9_rc_update_rate_correction_factors` | **project**: `chrome` | **sim**: 0.9915 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:12285
+++ reveal:train:7804
@@ -4,11 +4,11 @@
  double rate_correction_factor = get_rate_correction_factor ( cpi ) ;
  double adjustment_limit ;
  int projected_size_based_on_q = 0 ;
  if ( cpi -> rc . is_src_frame_alt_ref ) return ;
  vp9_clear_system_state ( ) ;
- projected_size_based_on_q = estimate_bits_at_q ( cm -> frame_type , cm -> base_qindex , cm -> MBs , rate_correction_factor ) ;
+ projected_size_based_on_q = estimate_bits_at_q ( cm -> frame_type , cm -> base_qindex , cm -> MBs , rate_correction_factor , cm -> bit_depth ) ;
  if ( projected_size_based_on_q > 0 ) correction_factor = ( 100 * cpi -> rc . projected_frame_size ) / projected_size_based_on_q ;
  switch ( damp_var ) {
  case 0 : adjustment_limit = 0.75 ;
  break ;
  case 1 : adjustment_limit = 0.375 ;
```

## reveal_clean_12298_7294
- **IDs**: `reveal:train:12298` -> `reveal:train:7294` | **func**: `WRITE_CLASS_ENCODER` | **project**: `debian` | **sim**: 0.969 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:12298
+++ reveal:train:7294
@@ -13,18 +13,18 @@
  : : decode ( ticket , bl ) ;
  : : decode ( session_key , bl ) ;
  }
  }
  ;
- WRITE_CLASS_ENCODER ( CephXServiceTicketInfo ) struct CephXAuthorize {
- uint64_t nonce ;
+ WRITE_CLASS_ENCODER ( CephXServiceTicketInfo ) struct CephXAuthorizeChallenge : public AuthAuthorizerChallenge {
+ uint64_t server_challenge ;
  void encode ( bufferlist & bl ) const {
  __u8 struct_v = 1 ;
  : : encode ( struct_v , bl ) ;
- : : encode ( nonce , bl ) ;
+ : : encode ( server_challenge , bl ) ;
  }
  void decode ( bufferlist : : iterator & bl ) {
  __u8 struct_v ;
  : : decode ( struct_v , bl ) ;
- : : decode ( nonce , bl ) ;
+ : : decode ( server_challenge , bl ) ;
  }
  }
```

## reveal_clean_12345_4933
- **IDs**: `reveal:train:12345` -> `reveal:train:4933` | **func**: `decode_frame` | **project**: `debian` | **sim**: 0.9587 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:12345
+++ reveal:train:4933
@@ -1,9 +1,8 @@
 static int decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
  SgiState * s = avctx -> priv_data ;
- AVFrame * picture = data ;
- AVFrame * p = & s -> picture ;
+ AVFrame * p = data ;
  unsigned int dimension , rle ;
  int ret = 0 ;
  uint8_t * out_buf , * out_end ;
  bytestream2_init ( & s -> g , avpkt -> data , avpkt -> size ) ;
  if ( bytestream2_get_bytes_left ( & s -> g ) < SGI_HEADER_SIZE ) {
@@ -41,13 +40,11 @@
  av_log ( avctx , AV_LOG_ERROR , "wrong picture format\n" ) ;
  return - 1 ;
  }
  if ( av_image_check_size ( s -> width , s -> height , 0 , avctx ) ) return - 1 ;
  avcodec_set_dimensions ( avctx , s -> width , s -> height ) ;
- if ( p -> data [ 0 ] ) avctx -> release_buffer ( avctx , p ) ;
- p -> reference = 0 ;
- if ( ff_get_buffer ( avctx , p ) < 0 ) {
+ if ( ff_get_buffer ( avctx , p , 0 ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed.\n" ) ;
  return - 1 ;
  }
  p -> pict_type = AV_PICTURE_TYPE_I ;
  p -> key_frame = 1 ;
@@ -60,11 +57,10 @@
  }
  else {
  ret = read_uncompressed_sgi ( out_buf , out_end , s ) ;
  }
  if ( ret == 0 ) {
- * picture = s -> picture ;
  * got_frame = 1 ;
  return avpkt -> size ;
  }
  else {
  return ret ;
```

## reveal_clean_12369_7785
- **IDs**: `reveal:train:12369` -> `reveal:train:7785` | **func**: `prc_destroy` | **project**: `debian` | **sim**: 0.8913 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (statement_added)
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

## reveal_clean_12372_3702
- **IDs**: `reveal:train:12372` -> `reveal:train:3702` | **func**: `krb5_encode_krbsecretkey` | **project**: `debian` | **sim**: 0.9897 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (bounds_check)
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

## reveal_clean_12393_1996
- **IDs**: `reveal:train:12393` -> `reveal:train:1996` | **func**: `_connectDB` | **project**: `debian` | **sim**: 0.965 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (call_added)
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

## reveal_clean_12410_3354
- **IDs**: `reveal:train:12410` -> `reveal:train:3354` | **func**: `dissect_h225_Setup_UUIE` | **project**: `debian` | **sim**: 0.9201 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (constant_changed)
```diff
--- reveal:train:12410
+++ reveal:train:3354
@@ -3,10 +3,14 @@
  contains_faststart = FALSE ;
  offset = dissect_per_sequence ( tvb , offset , actx , tree , hf_index , ett_h225_Setup_UUIE , Setup_UUIE_sequence ) ;
   h225_pi = ( h225_packet_info * ) p_get_proto_data ( wmem_packet_scope ( ) , actx -> pinfo , proto_h225 , 0 ) ;
  if ( h225_pi != NULL ) {
  h225_pi -> cs_type = H225_SETUP ;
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

## reveal_clean_12423_13101
- **IDs**: `reveal:train:12423` -> `reveal:train:13101` | **func**: `pass0` | **project**: `chrome` | **sim**: 0.9866 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:12423
+++ reveal:train:13101
@@ -5,13 +5,13 @@
  NULL , 0 }
  ;
  if ( vpx_codec_enc_init ( & codec , encoder -> codec_interface ( ) , cfg , 0 ) ) die_codec ( & codec , "Failed to initialize encoder" ) ;
  while ( vpx_img_read ( raw , infile ) ) {
  ++ frame_count ;
- get_frame_stats ( & codec , raw , frame_count , 1 , 0 , VPX_DL_BEST_QUALITY , & stats ) ;
+ get_frame_stats ( & codec , raw , frame_count , 1 , 0 , VPX_DL_GOOD_QUALITY , & stats ) ;
  }
- while ( get_frame_stats ( & codec , NULL , frame_count , 1 , 0 , VPX_DL_BEST_QUALITY , & stats ) ) {
+ while ( get_frame_stats ( & codec , NULL , frame_count , 1 , 0 , VPX_DL_GOOD_QUALITY , & stats ) ) {
  }
  printf ( "Pass 0 complete. Processed %d frames.\n" , frame_count ) ;
  if ( vpx_codec_destroy ( & codec ) ) die_codec ( & codec , "Failed to destroy codec." ) ;
  return stats ;
  }
```

## reveal_clean_12426_1963
- **IDs**: `reveal:train:12426` -> `reveal:train:1963` | **func**: `dissect_adb` | **project**: `debian` | **sim**: 0.9657 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (bounds_check)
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

## reveal_clean_12517_6004
- **IDs**: `reveal:train:12517` -> `reveal:train:6004` | **func**: `qcelp_decode_frame` | **project**: `debian` | **sim**: 0.9984 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:12517
+++ reveal:train:6004
@@ -7,11 +7,11 @@
  int i , ret ;
  float quantized_lspf [ 10 ] , lpc [ 10 ] ;
  float gain [ 16 ] ;
  float * formant_mem ;
  frame -> nb_samples = 160 ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  outbuffer = ( float * ) frame -> data [ 0 ] ;
  if ( ( q -> bitrate = determine_bitrate ( avctx , buf_size , & buf ) ) == I_F_Q ) {
```

## reveal_clean_12547_17460
- **IDs**: `reveal:train:12547` -> `reveal:train:17460` | **func**: `modsecurity_tx_init` | **project**: `debian` | **sim**: 0.9992 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_target_changed)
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

## reveal_clean_12578_17179
- **IDs**: `reveal:train:12578` -> `reveal:train:17179` | **func**: `proc_connectinfo` | **project**: `debian` | **sim**: 0.8511 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (size_clamped)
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

## reveal_clean_12602_6918
- **IDs**: `reveal:train:12602` -> `reveal:train:6918` | **func**: `SPL_METHOD(SplFileObject,fread)` | **project**: `debian` | **sim**: 0.9191 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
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

## reveal_clean_12614_5592
- **IDs**: `reveal:train:12614` -> `reveal:train:5592` | **func**: `write_modes_sb` | **project**: `chrome` | **sim**: 0.9956 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:12614
+++ reveal:train:5592
@@ -5,11 +5,11 @@
  const int bs = ( 1 << bsl ) / 4 ;
  PARTITION_TYPE partition ;
  BLOCK_SIZE subsize ;
  const MODE_INFO * m = NULL ;
  if ( mi_row >= cm -> mi_rows || mi_col >= cm -> mi_cols ) return ;
- m = cm -> mi_grid_visible [ mi_row * cm -> mi_stride + mi_col ] ;
+ m = cm -> mi [ mi_row * cm -> mi_stride + mi_col ] . src_mi ;
  partition = partition_lookup [ bsl ] [ m -> mbmi . sb_type ] ;
  write_partition ( cm , xd , bs , mi_row , mi_col , partition , bsize , w ) ;
  subsize = get_subsize ( bsize , partition ) ;
  if ( subsize < BLOCK_8X8 ) {
  write_modes_b ( cpi , tile , w , tok , tok_end , mi_row , mi_col ) ;
```

## reveal_clean_12636_10012
- **IDs**: `reveal:train:12636` -> `reveal:train:10012` | **func**: `T_UConverter_fromUnicode_UTF32_LE` | **project**: `chrome` | **sim**: 0.999 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void T_UConverter_fromUnicode_UTF32_LE ( UConverterFromUnicodeArgs * args , UErrorCode * err )`
- **after_sig**: `static void U_CALLCONV T_UConverter_fromUnicode_UTF32_LE ( UConverterFromUnicodeArgs * args , UErrorCode * err )`
```diff
--- reveal:train:12636
+++ reveal:train:10012
@@ -1,6 +1,6 @@
-static void T_UConverter_fromUnicode_UTF32_LE ( UConverterFromUnicodeArgs * args , UErrorCode * err ) {
+static void U_CALLCONV T_UConverter_fromUnicode_UTF32_LE ( UConverterFromUnicodeArgs * args , UErrorCode * err ) {
  const UChar * mySource = args -> source ;
  unsigned char * myTarget ;
  const UChar * sourceLimit = args -> sourceLimit ;
  const unsigned char * targetLimit = ( unsigned char * ) args -> targetLimit ;
  UChar32 ch , ch2 ;
```

## reveal_clean_12644_1677
- **IDs**: `reveal:train:12644` -> `reveal:train:1677` | **func**: `vp9_quantize_dc` | **project**: `chrome` | **sim**: 0.981 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (variable_changed)
- **before_sig**: `void vp9_quantize_dc ( const int16_t * coeff_ptr , int skip_block , const int16_t * round_ptr , const int16_t quant , int16_t * qcoeff_ptr , int16_t * dqcoeff_ptr , const int16_t d`
- **after_sig**: `void vp9_quantize_dc ( const tran_low_t * coeff_ptr , int skip_block , const int16_t * round_ptr , const int16_t quant , tran_low_t * qcoeff_ptr , tran_low_t * dqcoeff_ptr , const `
```diff
--- reveal:train:12644
+++ reveal:train:1677
@@ -1,6 +1,6 @@
-void vp9_quantize_dc ( const int16_t * coeff_ptr , int skip_block , const int16_t * round_ptr , const int16_t quant , int16_t * qcoeff_ptr , int16_t * dqcoeff_ptr , const int16_t dequant_ptr , uint16_t * eob_ptr ) {
+void vp9_quantize_dc ( const tran_low_t * coeff_ptr , int skip_block , const int16_t * round_ptr , const int16_t quant , tran_low_t * qcoeff_ptr , tran_low_t * dqcoeff_ptr , const int16_t dequant_ptr , uint16_t * eob_ptr ) {
  const int rc = 0 ;
  const int coeff = coeff_ptr [ rc ] ;
  const int coeff_sign = ( coeff >> 31 ) ;
  const int abs_coeff = ( coeff ^ coeff_sign ) - coeff_sign ;
  int tmp , eob = - 1 ;
```

## reveal_clean_12647_13481
- **IDs**: `reveal:train:12647` -> `reveal:train:13481` | **func**: `s_aes_process` | **project**: `debian` | **sim**: 0.9839 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (zero_init)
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

## reveal_clean_12682_17659
- **IDs**: `reveal:train:12682` -> `reveal:train:17659` | **func**: `decode_frame` | **project**: `debian` | **sim**: 0.9985 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:12682
+++ reveal:train:17659
@@ -46,11 +46,11 @@
  s -> packet_loss = 1 ;
  return 0 ;
  }
  }
  frame -> nb_samples = s -> samples_per_frame ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  s -> packet_loss = 1 ;
  return 0 ;
  }
  for ( i = 0 ;
```

## reveal_clean_12694_918
- **IDs**: `reveal:train:12694` -> `reveal:train:918` | **func**: `_IMAPToUnicodeWithOffsets` | **project**: `chrome` | **sim**: 0.9995 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _IMAPToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _IMAPToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:12694
+++ reveal:train:918
@@ -1,6 +1,6 @@
-static void _IMAPToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _IMAPToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
  UConverter * cnv ;
  const uint8_t * source , * sourceLimit ;
  UChar * target ;
  const UChar * targetLimit ;
  int32_t * offsets ;
```

## reveal_clean_12699_1708
- **IDs**: `reveal:train:12699` -> `reveal:train:1708` | **func**: `_LMBCSSafeClone` | **project**: `chrome` | **sim**: 0.9809 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (statement_added)
- **before_sig**: `static UConverter * _LMBCSSafeClone ( const UConverter * cnv , void * stackBuffer , int32_t * pBufferSize , UErrorCode * status )`
- **after_sig**: `static UConverter * U_CALLCONV _LMBCSSafeClone ( const UConverter * cnv , void * stackBuffer , int32_t * pBufferSize , UErrorCode * status )`
```diff
--- reveal:train:12699
+++ reveal:train:1708
@@ -1,6 +1,7 @@
-static UConverter * _LMBCSSafeClone ( const UConverter * cnv , void * stackBuffer , int32_t * pBufferSize , UErrorCode * status ) {
+static UConverter * U_CALLCONV _LMBCSSafeClone ( const UConverter * cnv , void * stackBuffer , int32_t * pBufferSize , UErrorCode * status ) {
+ ( void ) status ;
  LMBCSClone * newLMBCS ;
  UConverterDataLMBCS * extraInfo ;
  int32_t i ;
  if ( * pBufferSize <= 0 ) {
  * pBufferSize = ( int32_t ) sizeof ( LMBCSClone ) ;
```

## reveal_clean_12738_3808
- **IDs**: `reveal:train:12738` -> `reveal:train:3808` | **func**: `_ISCIIgetName` | **project**: `chrome` | **sim**: 0.988 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static const char * _ISCIIgetName ( const UConverter * cnv )`
- **after_sig**: `static const char * U_CALLCONV _ISCIIgetName ( const UConverter * cnv )`
```diff
--- reveal:train:12738
+++ reveal:train:3808
@@ -1,6 +1,6 @@
-static const char * _ISCIIgetName ( const UConverter * cnv ) {
+static const char * U_CALLCONV _ISCIIgetName ( const UConverter * cnv ) {
  if ( cnv -> extraInfo ) {
  UConverterDataISCII * myData = ( UConverterDataISCII * ) cnv -> extraInfo ;
  return myData -> name ;
  }
  return NULL ;
```

## reveal_clean_12769_2173
- **IDs**: `reveal:train:12769` -> `reveal:train:2173` | **func**: `srtp_unprotect` | **project**: `chrome` | **sim**: 0.9982 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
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

## reveal_clean_12783_18170
- **IDs**: `reveal:train:12783` -> `reveal:train:18170` | **func**: `i_alloc_byte_array` | **project**: `debian` | **sim**: 0.887 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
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

## reveal_clean_12803_733
- **IDs**: `reveal:train:12803` -> `reveal:train:733` | **func**: `_Latin1ToUnicodeWithOffsets` | **project**: `chrome` | **sim**: 0.9988 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _Latin1ToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _Latin1ToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:12803
+++ reveal:train:733
@@ -1,6 +1,6 @@
-static void _Latin1ToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _Latin1ToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
  const uint8_t * source ;
  UChar * target ;
  int32_t targetCapacity , length ;
  int32_t * offsets ;
  int32_t sourceIndex ;
```

## reveal_clean_12818_10042
- **IDs**: `reveal:train:12818` -> `reveal:train:10042` | **func**: `parse_RowsBuffer` | **project**: `debian` | **sim**: 0.9845 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int parse_RowsBuffer ( tvbuff_t * tvb , int offset , guint32 num_rows , struct CPMSetBindingsIn * bindingsin , struct rows_data * rowsin , gboolean is64bit , proto_tree * pa`
- **after_sig**: `static int parse_RowsBuffer ( tvbuff_t * tvb , packet_info * pinfo , int offset , guint32 num_rows , struct CPMSetBindingsIn * bindingsin , struct rows_data * rowsin , gboolean is6`
```diff
--- reveal:train:12818
+++ reveal:train:10042
@@ -1,6 +1,6 @@
-static int parse_RowsBuffer ( tvbuff_t * tvb , int offset , guint32 num_rows , struct CPMSetBindingsIn * bindingsin , struct rows_data * rowsin , gboolean is64bit , proto_tree * parent_tree , const char * fmt , ... ) {
+static int parse_RowsBuffer ( tvbuff_t * tvb , packet_info * pinfo , int offset , guint32 num_rows , struct CPMSetBindingsIn * bindingsin , struct rows_data * rowsin , gboolean is64bit , proto_tree * parent_tree , const char * fmt , ... ) {
  proto_tree * tree ;
  proto_item * item ;
  guint32 num ;
  const char * txt ;
  va_list ap ;
@@ -15,10 +15,10 @@
  proto_tree * row_tree ;
  row_tree = proto_tree_add_subtree_format ( tree , tvb , offset , 0 , ett_GetRowsRow , NULL , "Row[%d]" , num ) ;
  for ( col = 0 ;
  col < bindingsin -> ccolumns ;
  col ++ ) {
- parse_RowsBufferCol ( tvb , offset , num , col , bindingsin , rowsin , is64bit , row_tree , "Col[%d]" , col ) ;
+ parse_RowsBufferCol ( tvb , pinfo , offset , num , col , bindingsin , rowsin , is64bit , row_tree , "Col[%d]" , col ) ;
  }
  }
  return offset ;
  }
```

## reveal_clean_12891_14542
- **IDs**: `reveal:train:12891` -> `reveal:train:14542` | **func**: `parse_CCategSpec` | **project**: `debian` | **sim**: 0.9827 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `int parse_CCategSpec ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... )`
- **after_sig**: `int parse_CCategSpec ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... )`
```diff
--- reveal:train:12891
+++ reveal:train:14542
@@ -1,6 +1,6 @@
-int parse_CCategSpec ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... ) {
+int parse_CCategSpec ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... ) {
  proto_item * item ;
  proto_tree * tree ;
  va_list ap ;
  guint32 type ;
  const char * txt ;
@@ -11,9 +11,9 @@
  type = tvb_get_letohl ( tvb , offset ) ;
  proto_tree_add_uint ( tree , hf_mswsp_ccategspec_type , tvb , offset , 4 , type ) ;
  proto_item_append_text ( item , " Type %u" , type ) ;
  offset += 4 ;
  offset = parse_CSort ( tvb , offset , tree , pad_tree , "CSort" ) ;
- offset = parse_CRangeCategSpec ( tvb , offset , tree , pad_tree , "CRangeCategSpec" ) ;
+ offset = parse_CRangeCategSpec ( tvb , pinfo , offset , tree , pad_tree , "CRangeCategSpec" ) ;
  proto_item_set_end ( item , tvb , offset ) ;
  return offset ;
  }
```

## reveal_clean_12893_16768
- **IDs**: `reveal:train:12893` -> `reveal:train:16768` | **func**: `getulong` | **project**: `debian` | **sim**: 0.881 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (integer_type)
```diff
--- reveal:train:12893
+++ reveal:train:16768
@@ -1,11 +1,11 @@
 int getulong ( const char * numstr , unsigned long int * result ) {
- long long int val ;
+ unsigned long int val ;
  char * endptr ;
  errno = 0 ;
- val = strtoll ( numstr , & endptr , 0 ) ;
- if ( ( '\0' == * numstr ) || ( '\0' != * endptr ) || ( ERANGE == errno ) || ( val != ( unsigned long int ) val ) ) {
+ val = strtoul ( numstr , & endptr , 0 ) ;
+ if ( ( '\0' == * numstr ) || ( '\0' != * endptr ) || ( ERANGE == errno ) ) {
  return 0 ;
  }
- * result = ( unsigned long int ) val ;
+ * result = val ;
  return 1 ;
  }
```

## reveal_clean_12901_11264
- **IDs**: `reveal:train:12901` -> `reveal:train:11264` | **func**: `security_init` | **project**: `debian` | **sim**: 0.9302 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:12901
+++ reveal:train:11264
@@ -1,11 +1,9 @@
 static void security_init ( void ) {
  uintptr_t stack_chk_guard = _dl_setup_stack_chk_guard ( _dl_random ) ;
  # ifdef THREAD_SET_STACK_GUARD THREAD_SET_STACK_GUARD ( stack_chk_guard ) ;
  # else __stack_chk_guard = stack_chk_guard ;
- # endif if ( GLRO ( dl_pointer_guard ) ) {
- uintptr_t pointer_chk_guard = _dl_setup_pointer_guard ( _dl_random , stack_chk_guard ) ;
+ # endif uintptr_t pointer_chk_guard = _dl_setup_pointer_guard ( _dl_random , stack_chk_guard ) ;
  # ifdef THREAD_SET_POINTER_GUARD THREAD_SET_POINTER_GUARD ( pointer_chk_guard ) ;
  # endif __pointer_chk_guard_local = pointer_chk_guard ;
- }
  _dl_random = NULL ;
  }
```

## reveal_clean_12913_16788
- **IDs**: `reveal:train:12913` -> `reveal:train:16788` | **func**: `WRITE_CLASS_ENCODER` | **project**: `debian` | **sim**: 0.9463 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:12913
+++ reveal:train:16788
@@ -13,10 +13,12 @@
  }
  ;
  WRITE_CLASS_ENCODER ( CephXAuthorizeReply ) struct CephXAuthorizer : public AuthAuthorizer {
  private : CephContext * cct ;
  public : uint64_t nonce ;
+ bufferlist base_bl ;
  explicit CephXAuthorizer ( CephContext * cct_ ) : AuthAuthorizer ( CEPH_AUTH_CEPHX ) , cct ( cct_ ) , nonce ( 0 ) {
  }
  bool build_authorizer ( ) ;
  bool verify_reply ( bufferlist : : iterator & reply ) override ;
+ bool add_challenge ( CephContext * cct , bufferlist & challenge ) override ;
  }
```

## reveal_clean_12915_13510
- **IDs**: `reveal:train:12915` -> `reveal:train:13510` | **func**: `de_sub_addr` | **project**: `debian` | **sim**: 0.9975 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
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

## reveal_clean_12916_16161
- **IDs**: `reveal:train:12916` -> `reveal:train:16161` | **func**: `erase_line` | **project**: `debian` | **sim**: 0.974 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:12916
+++ reveal:train:16161
@@ -1,7 +1,7 @@
 static void erase_line ( AVCodecContext * avctx , int xoffset , int xlength ) {
  AnsiContext * s = avctx -> priv_data ;
  int i ;
  for ( i = 0 ;
  i < s -> font_height ;
- i ++ ) memset ( s -> frame . data [ 0 ] + ( s -> y + i ) * s -> frame . linesize [ 0 ] + xoffset , DEFAULT_BG_COLOR , xlength ) ;
+ i ++ ) memset ( s -> frame -> data [ 0 ] + ( s -> y + i ) * s -> frame -> linesize [ 0 ] + xoffset , DEFAULT_BG_COLOR , xlength ) ;
  }
```

## reveal_clean_12981_17034
- **IDs**: `reveal:train:12981` -> `reveal:train:17034` | **func**: `show_frame` | **project**: `debian` | **sim**: 0.9873 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:12981
+++ reveal:train:17034
@@ -44,12 +44,11 @@
  print_int ( "repeat_pict" , frame -> repeat_pict ) ;
  if ( frame -> color_range != AVCOL_RANGE_UNSPECIFIED ) print_str ( "color_range" , av_color_range_name ( frame -> color_range ) ) ;
  else print_str_opt ( "color_range" , av_color_range_name ( frame -> color_range ) ) ;
  if ( frame -> colorspace != AVCOL_SPC_UNSPECIFIED ) print_str ( "color_space" , av_color_space_name ( frame -> colorspace ) ) ;
  else print_str_opt ( "color_space" , av_color_space_name ( frame -> colorspace ) ) ;
- if ( frame -> color_primaries != AVCOL_PRI_UNSPECIFIED ) print_str ( "color_primaries" , av_color_primaries_name ( frame -> color_primaries ) ) ;
- else print_str_opt ( "color_primaries" , av_color_primaries_name ( frame -> color_primaries ) ) ;
+ print_primaries ( w , frame -> color_primaries ) ;
  if ( frame -> color_trc != AVCOL_TRC_UNSPECIFIED ) print_str ( "color_transfer" , av_color_transfer_name ( frame -> color_trc ) ) ;
  else print_str_opt ( "color_transfer" , av_color_transfer_name ( frame -> color_trc ) ) ;
  if ( frame -> chroma_location != AVCHROMA_LOC_UNSPECIFIED ) print_str ( "chroma_location" , av_chroma_location_name ( frame -> chroma_location ) ) ;
  else print_str_opt ( "chroma_location" , av_chroma_location_name ( frame -> chroma_location ) ) ;
  break ;
```

## reveal_clean_13020_2455
- **IDs**: `reveal:train:13020` -> `reveal:train:2455` | **func**: `lexescape` | **project**: `debian` | **sim**: 0.9872 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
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

## reveal_clean_13025_12934
- **IDs**: `reveal:train:13025` -> `reveal:train:12934` | **func**: `MCFUNC` | **project**: `debian` | **sim**: 0.9991 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:13025
+++ reveal:train:12934
@@ -1,8 +1,8 @@
 static void MCFUNC ( hl_motion ) ( H264Context * h , uint8_t * dest_y , uint8_t * dest_cb , uint8_t * dest_cr , qpel_mc_func ( * qpix_put ) [ 16 ] , h264_chroma_mc_func ( * chroma_put ) , qpel_mc_func ( * qpix_avg ) [ 16 ] , h264_chroma_mc_func ( * chroma_avg ) , h264_weight_func * weight_op , h264_biweight_func * weight_avg ) {
  const int mb_xy = h -> mb_xy ;
- const int mb_type = h -> cur_pic . f . mb_type [ mb_xy ] ;
+ const int mb_type = h -> cur_pic . mb_type [ mb_xy ] ;
  assert ( IS_INTER ( mb_type ) ) ;
  if ( HAVE_THREADS && ( h -> avctx -> active_thread_type & FF_THREAD_FRAME ) ) await_references ( h ) ;
  prefetch_motion ( h , 0 , PIXEL_SHIFT , CHROMA_IDC ) ;
  if ( IS_16X16 ( mb_type ) ) {
  mc_part ( h , 0 , 1 , 16 , 0 , dest_y , dest_cb , dest_cr , 0 , 0 , qpix_put [ 0 ] , chroma_put [ 0 ] , qpix_avg [ 0 ] , chroma_avg [ 0 ] , weight_op , weight_avg , IS_DIR ( mb_type , 0 , 0 ) , IS_DIR ( mb_type , 0 , 1 ) ) ;
```

## reveal_clean_13038_9915
- **IDs**: `reveal:train:13038` -> `reveal:train:9915` | **func**: `encode_function` | **project**: `debian` | **sim**: 0.98 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:13038
+++ reveal:train:9915
@@ -14,11 +14,11 @@
  if ( nargs == 2 ) {
  if ( encode_offset ( dec_args [ 0 ] , fop ) == E_SUCCESS ) {
  fop -> opcode = FOP_FUNC ;
  fop -> op . func . op = FFUNC_SEARCH ;
  fop -> op . func . string = ( u_char * ) strdup ( dec_args [ 1 ] ) ;
- fop -> op . func . slen = strescape ( ( char * ) fop -> op . func . string , ( char * ) fop -> op . func . string ) ;
+ fop -> op . func . slen = strescape ( ( char * ) fop -> op . func . string , ( char * ) fop -> op . func . string , strlen ( fop -> op . func . string ) + 1 ) ;
  ret = E_SUCCESS ;
  }
  else SCRIPT_ERROR ( "Unknown offset %s " , dec_args [ 0 ] ) ;
  }
  else SCRIPT_ERROR ( "Wrong number of arguments for function \"%s\" " , name ) ;
@@ -30,11 +30,11 @@
  char errbuf [ 100 ] ;
  if ( encode_offset ( dec_args [ 0 ] , fop ) == E_SUCCESS ) {
  fop -> opcode = FOP_FUNC ;
  fop -> op . func . op = FFUNC_REGEX ;
  fop -> op . func . string = ( u_char * ) strdup ( dec_args [ 1 ] ) ;
- fop -> op . func . slen = strescape ( ( char * ) fop -> op . func . string , ( char * ) fop -> op . func . string ) ;
+ fop -> op . func . slen = strescape ( ( char * ) fop -> op . func . string , ( char * ) fop -> op . func . string , strlen ( fop -> op . func . string ) + 1 ) ;
  ret = E_SUCCESS ;
  }
  else SCRIPT_ERROR ( "Unknown offset %s " , dec_args [ 0 ] ) ;
  err = regcomp ( & regex , ( const char * ) fop -> op . func . string , REG_EXTENDED | REG_NOSUB | REG_ICASE ) ;
  if ( err ) {
@@ -81,13 +81,13 @@
  else if ( ! strcmp ( name , "replace" ) ) {
  if ( nargs == 2 ) {
  fop -> op . func . op = FFUNC_REPLACE ;
  fop -> op . func . level = 5 ;
  fop -> op . func . string = ( u_char * ) strdup ( dec_args [ 0 ] ) ;
- fop -> op . func . slen = strescape ( ( char * ) fop -> op . func . string , ( char * ) fop -> op . func . string ) ;
+ fop -> op . func . slen = strescape ( ( char * ) fop -> op . func . string , ( char * ) fop -> op . func . string , strlen ( fop -> op . func . string ) + 1 ) ;
  fop -> op . func . replace = ( u_char * ) strdup ( dec_args [ 1 ] ) ;
- fop -> op . func . rlen = strescape ( ( char * ) fop -> op . func . replace , ( char * ) fop -> op . func . replace ) ;
+ fop -> op . func . rlen = strescape ( ( char * ) fop -> op . func . replace , ( char * ) fop -> op . func . replace , strlen ( fop -> op . func . replace ) + 1 ) ;
  ret = E_SUCCESS ;
  }
  else SCRIPT_ERROR ( "Wrong number of arguments for function \"%s\" " , name ) ;
  }
  else if ( ! strcmp ( name , "inject" ) ) {
@@ -139,11 +139,11 @@
  }
  else if ( ! strcmp ( name , "msg" ) ) {
  if ( nargs == 1 ) {
  fop -> op . func . op = FFUNC_MSG ;
  fop -> op . func . string = ( u_char * ) strdup ( dec_args [ 0 ] ) ;
- fop -> op . func . slen = strescape ( ( char * ) fop -> op . func . string , ( char * ) fop -> op . func . string ) ;
+ fop -> op . func . slen = strescape ( ( char * ) fop -> op . func . string , ( char * ) fop -> op . func . string , strlen ( fop -> op . func . string ) + 1 ) ;
  ret = E_SUCCESS ;
  }
  else SCRIPT_ERROR ( "Wrong number of arguments for function \"%s\" " , name ) ;
  }
  else if ( ! strcmp ( name , "exec" ) ) {
```
