# ReVeal Stage 1 Candidates — Batch 08/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_5814_8868
- **IDs**: `reveal:train:5814` -> `reveal:train:8868` | **func**: `basic_ec_math_simplified` | **project**: `debian` | **sim**: 0.9948 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:5814
+++ reveal:train:8868
@@ -37,21 +37,21 @@
  if ( err ) die ( "gcry_mpi_ec_set_point(G) failed\n" ) ;
  err = gcry_mpi_ec_set_mpi ( "d" , d , ctx ) ;
  if ( err ) die ( "gcry_mpi_ec_set_mpi(d) failed\n" ) ;
  err = gcry_pubkey_get_sexp ( & sexp , 0 , ctx ) ;
  if ( err ) fail ( "gcry_pubkey_get_sexp(0) failed: %s\n" , gpg_strerror ( err ) ) ;
- else if ( verbose ) print_sexp ( "Result of gcry_pubkey_get_sexp (0):\n" , sexp ) ;
+ else if ( debug ) print_sexp ( "Result of gcry_pubkey_get_sexp (0):\n" , sexp ) ;
  gcry_sexp_release ( sexp ) ;
  err = gcry_pubkey_get_sexp ( & sexp , GCRY_PK_GET_PUBKEY , ctx ) ;
  if ( err ) fail ( "gcry_pubkey_get_sexp(GET_PUBKEY) failed: %s\n" , gpg_strerror ( err ) ) ;
- else if ( verbose ) print_sexp ( "Result of gcry_pubkey_get_sexp (GET_PUBKEY):\n" , sexp ) ;
+ else if ( debug ) print_sexp ( "Result of gcry_pubkey_get_sexp (GET_PUBKEY):\n" , sexp ) ;
  gcry_sexp_release ( sexp ) ;
  err = gcry_mpi_ec_set_mpi ( "d" , NULL , ctx ) ;
  if ( err ) die ( "gcry_mpi_ec_set_mpi(d=NULL) failed\n" ) ;
  err = gcry_pubkey_get_sexp ( & sexp , 0 , ctx ) ;
  if ( err ) fail ( "gcry_pubkey_get_sexp(0 w/o d) failed: %s\n" , gpg_strerror ( err ) ) ;
- else if ( verbose ) print_sexp ( "Result of gcry_pubkey_get_sexp (0 w/o d):\n" , sexp ) ;
+ else if ( debug ) print_sexp ( "Result of gcry_pubkey_get_sexp (0 w/o d):\n" , sexp ) ;
  gcry_sexp_release ( sexp ) ;
  err = gcry_pubkey_get_sexp ( & sexp , GCRY_PK_GET_SECKEY , ctx ) ;
  if ( gpg_err_code ( err ) != GPG_ERR_NO_SECKEY ) fail ( "gcry_pubkey_get_sexp(GET_SECKEY) returned wrong error: %s\n" , gpg_strerror ( err ) ) ;
  gcry_sexp_release ( sexp ) ;
  err = gcry_mpi_ec_set_point ( "q" , NULL , ctx ) ;
```

## reveal_clean_5821_2172
- **IDs**: `reveal:train:5821` -> `reveal:train:2172` | **func**: `_LMBCSClose` | **project**: `chrome` | **sim**: 0.9947 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _LMBCSClose ( UConverter * _this )`
- **after_sig**: `static void U_CALLCONV _LMBCSClose ( UConverter * _this )`
```diff
--- reveal:train:5821
+++ reveal:train:2172
@@ -1,6 +1,6 @@
-static void _LMBCSClose ( UConverter * _this ) {
+static void U_CALLCONV _LMBCSClose ( UConverter * _this ) {
  if ( _this -> extraInfo != NULL ) {
  ulmbcs_byte_t Ix ;
  UConverterDataLMBCS * extraInfo = ( UConverterDataLMBCS * ) _this -> extraInfo ;
  for ( Ix = 0 ;
  Ix <= ULMBCS_GRP_LAST ;
```

## reveal_clean_5839_12447
- **IDs**: `reveal:train:5839` -> `reveal:train:12447` | **func**: `SPL_METHOD(SplFileObject,func_name)` | **project**: `debian` | **sim**: 0.9931 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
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

## reveal_clean_5842_16535
- **IDs**: `reveal:train:5842` -> `reveal:train:16535` | **func**: `evhttp_make_header_request` | **project**: `chrome` | **sim**: 0.9918 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (constant_changed)
```diff
--- reveal:train:5842
+++ reveal:train:16535
@@ -2,10 +2,10 @@
  const char * method ;
  evhttp_remove_header ( req -> output_headers , "Proxy-Connection" ) ;
  method = evhttp_method ( req -> type ) ;
  evbuffer_add_printf ( evcon -> output_buffer , "%s %s HTTP/%d.%d\r\n" , method , req -> uri , req -> major , req -> minor ) ;
  if ( req -> type == EVHTTP_REQ_POST && evhttp_find_header ( req -> output_headers , "Content-Length" ) == NULL ) {
- char size [ 12 ] ;
+ char size [ 22 ] ;
  evutil_snprintf ( size , sizeof ( size ) , "%ld" , ( long ) EVBUFFER_LENGTH ( req -> output_buffer ) ) ;
  evhttp_add_header ( req -> output_headers , "Content-Length" , size ) ;
  }
  }
```

## reveal_clean_5863_12733
- **IDs**: `reveal:train:5863` -> `reveal:train:12733` | **func**: `dissect_minipacket` | **project**: `debian` | **sim**: 0.9898 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:5863
+++ reveal:train:12733
@@ -8,14 +8,14 @@
  if ( iax_packet -> call_data ) {
  item = proto_tree_add_uint ( iax2_tree , hf_iax2_callno , tvb , 0 , 4 , iax_packet -> call_data -> forward_circuit_ids [ 0 ] ) ;
  PROTO_ITEM_SET_GENERATED ( item ) ;
  }
  proto_tree_add_uint ( iax2_tree , hf_iax2_minits , tvb , offset , 2 , ts ) ;
- iax2_add_ts_fields ( pinfo , iax2_tree , iax_packet , ( guint16 ) ts ) ;
+ iax2_add_ts_fields ( pinfo , iax2_tree , tvb , iax_packet , ( guint16 ) ts ) ;
  }
  else {
- iax2_add_ts_fields ( pinfo , iax2_tree , iax_packet , ( guint16 ) ts ) ;
+ iax2_add_ts_fields ( pinfo , iax2_tree , tvb , iax_packet , ( guint16 ) ts ) ;
  }
  offset += 2 ;
  col_add_fstr ( pinfo -> cinfo , COL_INFO , "Mini packet, source call# %d, timestamp %ums" , scallno , ts ) ;
  dissect_payload ( tvb , offset , pinfo , iax2_tree , main_tree , ts , FALSE , iax_packet ) ;
  iax_packet -> first_time = FALSE ;
```

## reveal_clean_5875_13727
- **IDs**: `reveal:train:5875` -> `reveal:train:13727` | **func**: `vp9_idct16x16_add` | **project**: `chrome` | **sim**: 0.9836 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `void vp9_idct16x16_add ( const int16_t * input , uint8_t * dest , int stride , int eob )`
- **after_sig**: `void vp9_idct16x16_add ( const tran_low_t * input , uint8_t * dest , int stride , int eob )`
```diff
--- reveal:train:5875
+++ reveal:train:13727
@@ -1,5 +1,5 @@
-void vp9_idct16x16_add ( const int16_t * input , uint8_t * dest , int stride , int eob ) {
+void vp9_idct16x16_add ( const tran_low_t * input , uint8_t * dest , int stride , int eob ) {
  if ( eob == 1 ) vp9_idct16x16_1_add ( input , dest , stride ) ;
  else if ( eob <= 10 ) vp9_idct16x16_10_add ( input , dest , stride ) ;
  else vp9_idct16x16_256_add ( input , dest , stride ) ;
  }
```

## reveal_clean_5889_13334
- **IDs**: `reveal:train:5889` -> `reveal:train:13334` | **func**: `ff_h264_execute_ref_pic_marking` | **project**: `debian` | **sim**: 0.9972 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:5889
+++ reveal:train:13334
@@ -42,11 +42,11 @@
  remove_long ( h , mmco [ i ] . long_arg , 0 ) ;
  h -> long_ref [ mmco [ i ] . long_arg ] = h -> cur_pic_ptr ;
  h -> long_ref [ mmco [ i ] . long_arg ] -> long_ref = 1 ;
  h -> long_ref_count ++ ;
  }
- h -> cur_pic_ptr -> f . reference |= h -> picture_structure ;
+ h -> cur_pic_ptr -> reference |= h -> picture_structure ;
  current_ref_assigned = 1 ;
  break ;
  case MMCO_SET_MAX_LONG : assert ( mmco [ i ] . long_arg <= 16 ) ;
  for ( j = mmco [ i ] . long_arg ;
  j < 16 ;
@@ -69,11 +69,11 @@
  default : assert ( 0 ) ;
  }
  }
  if ( ! current_ref_assigned ) {
  if ( h -> short_ref_count && h -> short_ref [ 0 ] == h -> cur_pic_ptr ) {
- h -> cur_pic_ptr -> f . reference = PICT_FRAME ;
+ h -> cur_pic_ptr -> reference = PICT_FRAME ;
  }
  else if ( h -> cur_pic_ptr -> long_ref ) {
  av_log ( h -> avctx , AV_LOG_ERROR , "illegal short term reference " "assignment for second field " "in complementary field pair " "(first field is long term)\n" ) ;
  err = AVERROR_INVALIDDATA ;
  }
@@ -84,11 +84,11 @@
  err = AVERROR_INVALIDDATA ;
  }
  if ( h -> short_ref_count ) memmove ( & h -> short_ref [ 1 ] , & h -> short_ref [ 0 ] , h -> short_ref_count * sizeof ( Picture * ) ) ;
  h -> short_ref [ 0 ] = h -> cur_pic_ptr ;
  h -> short_ref_count ++ ;
- h -> cur_pic_ptr -> f . reference |= h -> picture_structure ;
+ h -> cur_pic_ptr -> reference |= h -> picture_structure ;
  }
  }
  if ( h -> long_ref_count + h -> short_ref_count - ( h -> short_ref [ 0 ] == h -> cur_pic_ptr ) > h -> sps . ref_frame_count ) {
  av_log ( h -> avctx , AV_LOG_ERROR , "number of reference frames (%d+%d) exceeds max (%d;
  probably " "corrupt input), discarding one\n" , h -> long_ref_count , h -> short_ref_count , h -> sps . ref_frame_count ) ;
```

## reveal_clean_5902_15763
- **IDs**: `reveal:train:5902` -> `reveal:train:15763` | **func**: `dtls1_retrieve_buffered_fragment` | **project**: `debian` | **sim**: 0.9888 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int dtls1_retrieve_buffered_fragment ( SSL * s , int * ok )`
- **after_sig**: `static int dtls1_retrieve_buffered_fragment ( SSL * s , long max , int * ok )`
```diff
--- reveal:train:5902
+++ reveal:train:15763
@@ -1,6 +1,6 @@
-static int dtls1_retrieve_buffered_fragment ( SSL * s , int * ok ) {
+static int dtls1_retrieve_buffered_fragment ( SSL * s , long max , int * ok ) {
  pitem * item ;
  hm_fragment * frag ;
  int al ;
  * ok = 0 ;
  item = pqueue_peek ( s -> d1 -> buffered_messages ) ;
@@ -8,11 +8,11 @@
  frag = ( hm_fragment * ) item -> data ;
  if ( frag -> reassembly != NULL ) return 0 ;
  if ( s -> d1 -> handshake_read_seq == frag -> msg_header . seq ) {
  unsigned long frag_len = frag -> msg_header . frag_len ;
  pqueue_pop ( s -> d1 -> buffered_messages ) ;
- al = dtls1_preprocess_fragment ( s , & frag -> msg_header ) ;
+ al = dtls1_preprocess_fragment ( s , & frag -> msg_header , max ) ;
  if ( al == 0 ) {
  unsigned char * p = ( unsigned char * ) s -> init_buf -> data + DTLS1_HM_HEADER_LENGTH ;
  memcpy ( & p [ frag -> msg_header . frag_off ] , frag -> fragment , frag -> msg_header . frag_len ) ;
  }
  dtls1_hm_fragment_free ( frag ) ;
```

## reveal_clean_5908_15128
- **IDs**: `reveal:train:5908` -> `reveal:train:15128` | **func**: `vp9_quantize_fp_32x32_c` | **project**: `chrome` | **sim**: 0.9795 | **n_edits**: 5 | **sig_changed**: True | **old_acc**: False (variable_changed)
- **before_sig**: `void vp9_quantize_fp_32x32_c ( const int16_t * coeff_ptr , intptr_t n_coeffs , int skip_block , const int16_t * zbin_ptr , const int16_t * round_ptr , const int16_t * quant_ptr , c`
- **after_sig**: `void vp9_quantize_fp_32x32_c ( const tran_low_t * coeff_ptr , intptr_t n_coeffs , int skip_block , const int16_t * zbin_ptr , const int16_t * round_ptr , const int16_t * quant_ptr `
```diff
--- reveal:train:5908
+++ reveal:train:15128
@@ -1,13 +1,13 @@
-void vp9_quantize_fp_32x32_c ( const int16_t * coeff_ptr , intptr_t n_coeffs , int skip_block , const int16_t * zbin_ptr , const int16_t * round_ptr , const int16_t * quant_ptr , const int16_t * quant_shift_ptr , int16_t * qcoeff_ptr , int16_t * dqcoeff_ptr , const int16_t * dequant_ptr , int zbin_oq_value , uint16_t * eob_ptr , const int16_t * scan , const int16_t * iscan ) {
+void vp9_quantize_fp_32x32_c ( const tran_low_t * coeff_ptr , intptr_t n_coeffs , int skip_block , const int16_t * zbin_ptr , const int16_t * round_ptr , const int16_t * quant_ptr , const int16_t * quant_shift_ptr , tran_low_t * qcoeff_ptr , tran_low_t * dqcoeff_ptr , const int16_t * dequant_ptr , int zbin_oq_value , uint16_t * eob_ptr , const int16_t * scan , const int16_t * iscan ) {
  int i , eob = - 1 ;
  ( void ) zbin_ptr ;
  ( void ) quant_shift_ptr ;
  ( void ) zbin_oq_value ;
  ( void ) iscan ;
- vpx_memset ( qcoeff_ptr , 0 , n_coeffs * sizeof ( int16_t ) ) ;
- vpx_memset ( dqcoeff_ptr , 0 , n_coeffs * sizeof ( int16_t ) ) ;
+ vpx_memset ( qcoeff_ptr , 0 , n_coeffs * sizeof ( * qcoeff_ptr ) ) ;
+ vpx_memset ( dqcoeff_ptr , 0 , n_coeffs * sizeof ( * dqcoeff_ptr ) ) ;
  if ( ! skip_block ) {
  for ( i = 0 ;
  i < n_coeffs ;
  i ++ ) {
  const int rc = scan [ i ] ;
```

## reveal_clean_5931_1251
- **IDs**: `reveal:train:5931` -> `reveal:train:1251` | **func**: `xsltAttrTemplateValueProcessNode` | **project**: `chrome` | **sim**: 0.9457 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:5931
+++ reveal:train:1251
@@ -20,11 +20,18 @@
  }
  ret = xmlStrncat ( ret , str , cur - str ) ;
  str = cur ;
  cur ++ ;
  while ( ( * cur != 0 ) && ( * cur != '}
-' ) ) cur ++ ;
+' ) ) {
+ if ( ( * cur == '\'' ) || ( * cur == '"' ) ) {
+ char delim = * ( cur ++ ) ;
+ while ( ( * cur != 0 ) && ( * cur != delim ) ) cur ++ ;
+ if ( * cur != 0 ) cur ++ ;
+ }
+ else cur ++ ;
+ }
  if ( * cur == 0 ) {
  xsltTransformError ( ctxt , NULL , inst , "xsltAttrTemplateValueProcessNode: unmatched '{
 '\n" ) ;
  ret = xmlStrncat ( ret , str , cur - str ) ;
  return ( ret ) ;
```

## reveal_clean_5943_15368
- **IDs**: `reveal:train:5943` -> `reveal:train:15368` | **func**: `loop_filter_rows_mt` | **project**: `chrome` | **sim**: 0.9932 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:5943
+++ reveal:train:15368
@@ -4,11 +4,11 @@
  const int sb_cols = mi_cols_aligned_to_sb ( cm -> mi_cols ) >> MI_BLOCK_SIZE_LOG2 ;
  for ( r = start ;
  r < stop ;
  r += num_lf_workers ) {
  const int mi_row = r << MI_BLOCK_SIZE_LOG2 ;
- MODE_INFO * * const mi = cm -> mi_grid_visible + mi_row * cm -> mi_stride ;
+ MODE_INFO * const mi = cm -> mi + mi_row * cm -> mi_stride ;
  for ( c = 0 ;
  c < sb_cols ;
  ++ c ) {
  const int mi_col = c << MI_BLOCK_SIZE_LOG2 ;
  LOOP_FILTER_MASK lfm ;
```

## reveal_clean_5945_16548
- **IDs**: `reveal:train:5945` -> `reveal:train:16548` | **func**: `svq3_mc_dir` | **project**: `debian` | **sim**: 0.997 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:5945
+++ reveal:train:16548
@@ -18,12 +18,12 @@
  k = ( j >> 2 & 1 ) + ( i >> 1 & 2 ) + ( j >> 1 & 4 ) + ( i & 8 ) ;
  if ( mode != PREDICT_MODE ) {
  pred_motion ( h , k , part_width >> 2 , dir , 1 , & mx , & my ) ;
  }
  else {
- mx = s -> next_pic -> f . motion_val [ 0 ] [ b_xy ] [ 0 ] << 1 ;
- my = s -> next_pic -> f . motion_val [ 0 ] [ b_xy ] [ 1 ] << 1 ;
+ mx = s -> next_pic -> motion_val [ 0 ] [ b_xy ] [ 0 ] << 1 ;
+ my = s -> next_pic -> motion_val [ 0 ] [ b_xy ] [ 1 ] << 1 ;
  if ( dir == 0 ) {
  mx = mx * h -> frame_num_offset / h -> prev_frame_num_offset + 1 >> 1 ;
  my = my * h -> frame_num_offset / h -> prev_frame_num_offset + 1 >> 1 ;
  }
  else {
@@ -77,9 +77,9 @@
  if ( part_width == 8 && j < 8 ) AV_WN32A ( h -> mv_cache [ dir ] [ scan8 [ k ] + 1 + 1 * 8 ] , mv ) ;
  }
  if ( part_width == 8 && j < 8 ) AV_WN32A ( h -> mv_cache [ dir ] [ scan8 [ k ] + 1 ] , mv ) ;
  if ( part_width == 4 || part_height == 4 ) AV_WN32A ( h -> mv_cache [ dir ] [ scan8 [ k ] ] , mv ) ;
  }
- fill_rectangle ( h -> cur_pic . f . motion_val [ dir ] [ b_xy ] , part_width >> 2 , part_height >> 2 , h -> b_stride , pack16to32 ( mx , my ) , 4 ) ;
+ fill_rectangle ( h -> cur_pic . motion_val [ dir ] [ b_xy ] , part_width >> 2 , part_height >> 2 , h -> b_stride , pack16to32 ( mx , my ) , 4 ) ;
  }
  return 0 ;
  }
```

## reveal_clean_5988_11880
- **IDs**: `reveal:train:5988` -> `reveal:train:11880` | **func**: `_Latin1GetNextUChar` | **project**: `chrome` | **sim**: 0.9929 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static UChar32 _Latin1GetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static UChar32 U_CALLCONV _Latin1GetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:5988
+++ reveal:train:11880
@@ -1,6 +1,6 @@
-static UChar32 _Latin1GetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
+static UChar32 U_CALLCONV _Latin1GetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
  const uint8_t * source = ( const uint8_t * ) pArgs -> source ;
  if ( source < ( const uint8_t * ) pArgs -> sourceLimit ) {
  pArgs -> source = ( const char * ) ( source + 1 ) ;
  return * source ;
  }
```

## reveal_clean_6006_14775
- **IDs**: `reveal:train:6006` -> `reveal:train:14775` | **func**: `dissect_CPMCreateQuery` | **project**: `debian` | **sim**: 0.9949 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:6006
+++ reveal:train:14775
@@ -23,18 +23,18 @@
  }
  CRestrictionPresent = tvb_get_guint8 ( tvb , offset ) ;
  proto_tree_add_item ( tree , hf_mswsp_msg_cpmcreatequery_crestrictionpresent , tvb , offset , 1 , ENC_LITTLE_ENDIAN ) ;
  offset += 1 ;
  if ( CRestrictionPresent ) {
- offset = parse_CRestrictionArray ( tvb , offset , tree , pad_tree , "RestrictionArray" ) ;
+ offset = parse_CRestrictionArray ( tvb , pinfo , offset , tree , pad_tree , "RestrictionArray" ) ;
  }
  CSortSetPresent = tvb_get_guint8 ( tvb , offset ) ;
  proto_tree_add_item ( tree , hf_mswsp_msg_cpmcreatequery_csortpresent , tvb , offset , 1 , ENC_LITTLE_ENDIAN ) ;
  offset += 1 ;
  if ( CSortSetPresent ) {
  offset = parse_padding ( tvb , offset , 4 , tree , "paddingCSortSetPresent" ) ;
- offset = parse_CInGroupSortAggregSets ( tvb , offset , tree , pad_tree , "GroupSortAggregSets" ) ;
+ offset = parse_CInGroupSortAggregSets ( tvb , pinfo , offset , tree , pad_tree , "GroupSortAggregSets" ) ;
  }
  CCategorizationSetPresent = tvb_get_guint8 ( tvb , offset ) ;
  proto_tree_add_item ( tree , hf_mswsp_msg_cpmcreatequery_ccategpresent , tvb , offset , 1 , ENC_LITTLE_ENDIAN ) ;
  offset += 1 ;
  if ( CCategorizationSetPresent ) {
@@ -44,11 +44,11 @@
  proto_tree_add_uint ( tree , hf_mswsp_msg_cpmcreatequery_ccateg_count , tvb , offset , 4 , count ) ;
  offset += 4 ;
  for ( i = 0 ;
  i < count ;
  i ++ ) {
- offset = parse_CCategorizationSpec ( tvb , offset , tree , pad_tree , "categories[%u]" , i ) ;
+ offset = parse_CCategorizationSpec ( tvb , pinfo , offset , tree , pad_tree , "categories[%u]" , i ) ;
  }
  }
  offset = parse_padding ( tvb , offset , 4 , tree , "XXXX" ) ;
  offset = parse_CRowsetProperties ( tvb , offset , tree , pad_tree , "RowSetProperties" ) ;
  offset = parse_CPidMapper ( tvb , offset , tree , pad_tree , "PidMapper" ) ;
```

## reveal_clean_6018_12284
- **IDs**: `reveal:train:6018` -> `reveal:train:12284` | **func**: `kadm5_get_policy` | **project**: `debian` | **sim**: 0.9883 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_removed)
```diff
--- reveal:train:6018
+++ reveal:train:12284
@@ -17,11 +17,10 @@
  entry -> pw_min_life = t -> pw_min_life ;
  entry -> pw_max_life = t -> pw_max_life ;
  entry -> pw_min_length = t -> pw_min_length ;
  entry -> pw_min_classes = t -> pw_min_classes ;
  entry -> pw_history_num = t -> pw_history_num ;
- entry -> policy_refcnt = t -> policy_refcnt ;
  if ( handle -> api_version >= KADM5_API_VERSION_3 ) {
  entry -> pw_max_fail = t -> pw_max_fail ;
  entry -> pw_failcnt_interval = t -> pw_failcnt_interval ;
  entry -> pw_lockout_duration = t -> pw_lockout_duration ;
  }
```

## reveal_clean_6079_16095
- **IDs**: `reveal:train:6079` -> `reveal:train:16095` | **func**: `qemuAgentIORead` | **project**: `debian` | **sim**: 0.933 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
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

## reveal_clean_6083_13424
- **IDs**: `reveal:train:6083` -> `reveal:train:13424` | **func**: `MDC2_Update` | **project**: `debian` | **sim**: 0.9905 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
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

## reveal_clean_6085_18166
- **IDs**: `reveal:train:6085` -> `reveal:train:18166` | **func**: `find_command` | **project**: `debian` | **sim**: 0.9856 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:6085
+++ reveal:train:18166
@@ -18,11 +18,11 @@
  }
  else {
  for ( uint i = 0 ;
  commands [ i ] . func ;
  i ++ ) {
- if ( ! my_strnncoll ( & my_charset_latin1 , ( uchar * ) name , len , ( uchar * ) commands [ i ] . name , len ) && ( commands [ i ] . name [ len ] == '\0' ) && ( ! end || commands [ i ] . takes_params ) ) {
+ if ( ! my_strnncoll ( & my_charset_latin1 , ( uchar * ) name , len , ( uchar * ) commands [ i ] . name , len ) && ( commands [ i ] . name [ len ] == '\0' ) && ( ! end || ( commands [ i ] . takes_params && get_arg ( name , CHECK ) ) ) ) {
  index = i ;
  break ;
  }
  }
  }
```

## reveal_clean_6098_1932
- **IDs**: `reveal:train:6098` -> `reveal:train:1932` | **func**: `xwd_decode_frame` | **project**: `debian` | **sim**: 0.9857 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:6098
+++ reveal:train:1932
@@ -1,7 +1,7 @@
 static int xwd_decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
- AVFrame * p = avctx -> coded_frame ;
+ AVFrame * p = data ;
  const uint8_t * buf = avpkt -> data ;
  int i , ret , buf_size = avpkt -> size ;
  uint32_t version , header_size , vclass , ncolors ;
  uint32_t xoffset , be , bpp , lsize , rsize ;
  uint32_t pixformat , pixdepth , bunit , bitorder , bpad ;
@@ -122,13 +122,11 @@
  }
  if ( avctx -> pix_fmt == AV_PIX_FMT_NONE ) {
  av_log_ask_for_sample ( avctx , "unknown file: bpp %d, pixdepth %d, vclass %d\n" , bpp , pixdepth , vclass ) ;
  return AVERROR_PATCHWELCOME ;
  }
- if ( p -> data [ 0 ] ) avctx -> release_buffer ( avctx , p ) ;
- p -> reference = 0 ;
- if ( ( ret = ff_get_buffer ( avctx , p ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , p , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  p -> key_frame = 1 ;
  p -> pict_type = AV_PICTURE_TYPE_I ;
@@ -155,8 +153,7 @@
  bytestream2_get_bufferu ( & gb , ptr , rsize ) ;
  bytestream2_skipu ( & gb , lsize - rsize ) ;
  ptr += p -> linesize [ 0 ] ;
  }
  * got_frame = 1 ;
- * ( AVFrame * ) data = * p ;
  return buf_size ;
  }
```

## reveal_clean_6155_3381
- **IDs**: `reveal:train:6155` -> `reveal:train:3381` | **func**: `as_mysql_job_complete` | **project**: `debian` | **sim**: 0.9629 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:6155
+++ reveal:train:3381
@@ -53,20 +53,12 @@
  job_ptr -> comment = comment ;
  }
  }
  query = xstrdup_printf ( "update \"%s_%s\" set " "mod_time=UNIX_TIMESTAMP(), " "time_end=%ld, state=%d" , mysql_conn -> cluster_name , job_table , end_time , job_state ) ;
  if ( job_ptr -> derived_ec != NO_VAL ) xstrfmtcat ( query , ", derived_ec=%u" , job_ptr -> derived_ec ) ;
- if ( job_ptr -> comment ) {
- char * comment = slurm_add_slash_to_quotes ( job_ptr -> comment ) ;
- xstrfmtcat ( query , ", derived_es='%s'" , comment ) ;
- xfree ( comment ) ;
- }
- if ( job_ptr -> admin_comment ) {
- char * comment = slurm_add_slash_to_quotes ( job_ptr -> admin_comment ) ;
- xstrfmtcat ( query , ", admin_comment='%s'" , comment ) ;
- xfree ( comment ) ;
- }
+ if ( job_ptr -> comment ) xstrfmtcat ( query , ", derived_es='%s'" , job_ptr -> comment ) ;
+ if ( job_ptr -> admin_comment ) xstrfmtcat ( query , ", admin_comment='%s'" , job_ptr -> admin_comment ) ;
  exit_code = job_ptr -> exit_code ;
  if ( exit_code == 1 ) {
  exit_code = 256 ;
  }
  xstrfmtcat ( query , ", exit_code=%d, kill_requid=%d where job_db_inx=%" PRIu64 ";
```

## reveal_clean_6257_207
- **IDs**: `reveal:train:6257` -> `reveal:train:207` | **func**: `_ISCIIClose` | **project**: `chrome` | **sim**: 0.9882 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _ISCIIClose ( UConverter * cnv )`
- **after_sig**: `static void U_CALLCONV _ISCIIClose ( UConverter * cnv )`
```diff
--- reveal:train:6257
+++ reveal:train:207
@@ -1,6 +1,6 @@
-static void _ISCIIClose ( UConverter * cnv ) {
+static void U_CALLCONV _ISCIIClose ( UConverter * cnv ) {
  if ( cnv -> extraInfo != NULL ) {
  if ( ! cnv -> isExtraLocal ) {
  uprv_free ( cnv -> extraInfo ) ;
  }
  cnv -> extraInfo = NULL ;
```

## reveal_clean_6336_17358
- **IDs**: `reveal:train:6336` -> `reveal:train:17358` | **func**: `u_scanf_scidbl_handler` | **project**: `chrome` | **sim**: 0.9858 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:6336
+++ reveal:train:17358
@@ -1,6 +1,8 @@
 static int32_t u_scanf_scidbl_handler ( UFILE * input , u_scanf_spec_info * info , ufmt_args * args , const UChar * fmt , int32_t * fmtConsumed , int32_t * argConverted ) {
+ ( void ) fmt ;
+ ( void ) fmtConsumed ;
  int32_t len ;
  double num ;
  UNumberFormat * scientificFormat , * genericFormat ;
  double scientificResult , genericResult ;
  int32_t scientificParsePos = 0 , genericParsePos = 0 , parsePos = 0 ;
```

## reveal_clean_6338_6869
- **IDs**: `reveal:train:6338` -> `reveal:train:6869` | **func**: `imap_auth_login` | **project**: `debian` | **sim**: 0.9907 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:6338
+++ reveal:train:6869
@@ -7,12 +7,12 @@
  return IMAP_AUTH_UNAVAIL ;
  }
  if ( mutt_account_getuser ( & idata -> conn -> account ) < 0 ) return IMAP_AUTH_FAILURE ;
  if ( mutt_account_getpass ( & idata -> conn -> account ) < 0 ) return IMAP_AUTH_FAILURE ;
  mutt_message ( _ ( "Logging in..." ) ) ;
- imap_quote_string ( q_user , sizeof ( q_user ) , idata -> conn -> account . user ) ;
- imap_quote_string ( q_pass , sizeof ( q_pass ) , idata -> conn -> account . pass ) ;
+ imap_quote_string ( q_user , sizeof ( q_user ) , idata -> conn -> account . user , false ) ;
+ imap_quote_string ( q_pass , sizeof ( q_pass ) , idata -> conn -> account . pass , false ) ;
  if ( DebugLevel < IMAP_LOG_PASS ) mutt_debug ( 2 , "Sending LOGIN command for %s...\n" , idata -> conn -> account . user ) ;
  snprintf ( buf , sizeof ( buf ) , "LOGIN %s %s" , q_user , q_pass ) ;
  rc = imap_exec ( idata , buf , IMAP_CMD_FAIL_OK | IMAP_CMD_PASS ) ;
  if ( ! rc ) {
  mutt_clear_error ( ) ;
```

## reveal_clean_6352_9109
- **IDs**: `reveal:train:6352` -> `reveal:train:9109` | **func**: `tta_decode_frame` | **project**: `debian` | **sim**: 0.999 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:6352
+++ reveal:train:9109
@@ -9,11 +9,11 @@
  if ( avctx -> err_recognition & AV_EF_CRCCHECK ) {
  if ( buf_size < 4 || tta_check_crc ( s , buf , buf_size - 4 ) ) return AVERROR_INVALIDDATA ;
  }
  init_get_bits ( & s -> gb , buf , buf_size * 8 ) ;
  frame -> nb_samples = framelen ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  if ( s -> bps == 3 ) s -> decode_buffer = ( int32_t * ) frame -> data [ 0 ] ;
  for ( i = 0 ;
```

## reveal_clean_6389_10604
- **IDs**: `reveal:train:6389` -> `reveal:train:10604` | **func**: `dissect_CPMGetRows` | **project**: `debian` | **sim**: 0.9988 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:6389
+++ reveal:train:10604
@@ -83,11 +83,11 @@
  break ;
  default : break ;
  }
  if ( b_has_arch && bindingsin && rowsin ) {
  offset = parse_padding ( tvb , offset , rowsin -> cbreserved , pad_tree , "paddingRows" ) ;
- parse_RowsBuffer ( tvb , offset , num_rows , bindingsin , rowsin , b_64bit_mode , tree , "Rows" ) ;
+ parse_RowsBuffer ( tvb , pinfo , offset , num_rows , bindingsin , rowsin , b_64bit_mode , tree , "Rows" ) ;
  }
  else {
  gint nbytes = tvb_reported_length_remaining ( tvb , offset ) ;
  proto_tree_add_expert_format ( tree , pinfo , & ei_missing_msg_context , tvb , offset , nbytes , "Undissected %d bytes (due to missing preceding msg(s))" , nbytes ) ;
  }
```

## reveal_clean_6432_13699
- **IDs**: `reveal:train:6432` -> `reveal:train:13699` | **func**: `adx_decode_frame` | **project**: `debian` | **sim**: 0.9974 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:6432
+++ reveal:train:13699
@@ -31,11 +31,11 @@
  return avpkt -> size ;
  }
  return AVERROR_INVALIDDATA ;
  }
  frame -> nb_samples = num_blocks * BLOCK_SAMPLES ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  samples = ( int16_t * * ) frame -> extended_data ;
  samples_offset = 0 ;
```

## reveal_clean_6436_13056
- **IDs**: `reveal:train:6436` -> `reveal:train:13056` | **func**: `ff_wmv2_decode_mb` | **project**: `debian` | **sim**: 0.9989 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:6436
+++ reveal:train:13056
@@ -2,11 +2,11 @@
  Wmv2Context * const w = ( Wmv2Context * ) s ;
  int cbp , code , i ;
  uint8_t * coded_val ;
  if ( w -> j_type ) return 0 ;
  if ( s -> pict_type == AV_PICTURE_TYPE_P ) {
- if ( IS_SKIP ( s -> current_picture . f . mb_type [ s -> mb_y * s -> mb_stride + s -> mb_x ] ) ) {
+ if ( IS_SKIP ( s -> current_picture . mb_type [ s -> mb_y * s -> mb_stride + s -> mb_x ] ) ) {
  s -> mb_intra = 0 ;
  for ( i = 0 ;
  i < 6 ;
  i ++ ) s -> block_last_index [ i ] = - 1 ;
  s -> mv_dir = MV_DIR_FORWARD ;
```

## reveal_clean_6450_5707
- **IDs**: `reveal:train:6450` -> `reveal:train:5707` | **func**: `decodenetnum` | **project**: `debian` | **sim**: 0.9883 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (boundary_condition)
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

## reveal_clean_6455_16649
- **IDs**: `reveal:train:6455` -> `reveal:train:16649` | **func**: `encode_msg` | **project**: `debian` | **sim**: 0.9885 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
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

## reveal_clean_6480_16839
- **IDs**: `reveal:train:6480` -> `reveal:train:16839` | **func**: `build_inter_predictors` | **project**: `chrome` | **sim**: 0.8983 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:6480
+++ reveal:train:16839
@@ -1,8 +1,8 @@
 static void build_inter_predictors ( MACROBLOCKD * xd , int plane , int block , int bw , int bh , int x , int y , int w , int h , int mi_x , int mi_y ) {
  struct macroblockd_plane * const pd = & xd -> plane [ plane ] ;
- const MODE_INFO * mi = xd -> mi [ 0 ] ;
+ const MODE_INFO * mi = xd -> mi [ 0 ] . src_mi ;
  const int is_compound = has_second_ref ( & mi -> mbmi ) ;
  const InterpKernel * kernel = vp9_get_interp_kernel ( mi -> mbmi . interp_filter ) ;
  int ref ;
  for ( ref = 0 ;
  ref < 1 + is_compound ;
@@ -29,8 +29,14 @@
  xs = ys = 16 ;
  }
  subpel_x = scaled_mv . col & SUBPEL_MASK ;
  subpel_y = scaled_mv . row & SUBPEL_MASK ;
  pre += ( scaled_mv . row >> SUBPEL_BITS ) * pre_buf -> stride + ( scaled_mv . col >> SUBPEL_BITS ) ;
+ # if CONFIG_VP9_HIGHBITDEPTH if ( xd -> cur_buf -> flags & YV12_FLAG_HIGHBITDEPTH ) {
+ high_inter_predictor ( pre , pre_buf -> stride , dst , dst_buf -> stride , subpel_x , subpel_y , sf , w , h , ref , kernel , xs , ys , xd -> bd ) ;
+ }
+ else {
  inter_predictor ( pre , pre_buf -> stride , dst , dst_buf -> stride , subpel_x , subpel_y , sf , w , h , ref , kernel , xs , ys ) ;
  }
+ # else inter_predictor ( pre , pre_buf -> stride , dst , dst_buf -> stride , subpel_x , subpel_y , sf , w , h , ref , kernel , xs , ys ) ;
+ # endif }
  }
```

## reveal_clean_6482_4111
- **IDs**: `reveal:train:6482` -> `reveal:train:4111` | **func**: `dissect_CPMSetBindings` | **project**: `debian` | **sim**: 0.9979 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:6482
+++ reveal:train:4111
@@ -40,11 +40,11 @@
  request . acolumns = ( struct CTableColumn * ) wmem_alloc ( wmem_file_scope ( ) , sizeof ( struct CTableColumn ) * num ) ;
  for ( n = 0 ;
  n < num ;
  n ++ ) {
  offset = parse_padding ( tvb , offset , 4 , pad_tree , "padding_aColumns[%u]" , n ) ;
- offset = parse_CTableColumn ( tvb , offset , tree , pad_tree , & request . acolumns [ n ] , "aColumns[%u]" , n ) ;
+ offset = parse_CTableColumn ( tvb , pinfo , offset , tree , pad_tree , & request . acolumns [ n ] , "aColumns[%u]" , n ) ;
  }
  data = find_or_create_message_data ( ct , pinfo , 0xD0 , in , private_data ) ;
  if ( data ) {
  data -> content . bindingsin = request ;
  }
```

## reveal_clean_6554_10565
- **IDs**: `reveal:train:6554` -> `reveal:train:10565` | **func**: `add_edge_h` | **project**: `debian` | **sim**: 0.9934 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:6554
+++ reveal:train:10565
@@ -10,11 +10,11 @@
  int weight ;
  if ( sscanf ( c -> buffer , "%*d %*x " MAX_STRING " " MAX_STRING " " MAX_STRING " " MAX_STRING " %x %d" , from_name , to_name , to_address , to_port , & options , & weight ) != 6 ) {
  logger ( LOG_ERR , "Got bad %s from %s (%s)" , "ADD_EDGE" , c -> name , c -> hostname ) ;
  return false ;
  }
- if ( ! check_id ( from_name ) || ! check_id ( to_name ) ) {
+ if ( ! check_id ( from_name ) || ! check_id ( to_name ) || ! strcmp ( from_name , to_name ) ) {
  logger ( LOG_ERR , "Got bad %s from %s (%s): %s" , "ADD_EDGE" , c -> name , c -> hostname , "invalid name" ) ;
  return false ;
  }
  if ( seen_request ( c -> buffer ) ) {
  return true ;
```

## reveal_clean_6555_14247
- **IDs**: `reveal:train:6555` -> `reveal:train:14247` | **func**: `initial_reordering_consonant_syllable` | **project**: `chrome` | **sim**: 0.9903 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static void initial_reordering_consonant_syllable ( const hb_ot_shape_plan_t * plan , hb_face_t * face , hb_buffer_t * buffer , unsigned int start , unsigned int end )`
- **after_sig**: `static void initial_reordering_consonant_syllable ( hb_buffer_t * buffer , unsigned int start , unsigned int end )`
```diff
--- reveal:train:6555
+++ reveal:train:14247
@@ -1,6 +1,6 @@
-static void initial_reordering_consonant_syllable ( const hb_ot_shape_plan_t * plan , hb_face_t * face , hb_buffer_t * buffer , unsigned int start , unsigned int end ) {
+static void initial_reordering_consonant_syllable ( hb_buffer_t * buffer , unsigned int start , unsigned int end ) {
  hb_glyph_info_t * info = buffer -> info ;
  unsigned int base = end ;
  bool has_reph = false ;
  {
  unsigned int limit = start ;
```

## reveal_clean_6570_8316
- **IDs**: `reveal:train:6570` -> `reveal:train:8316` | **func**: `vp9_idct8x8_add` | **project**: `chrome` | **sim**: 0.9836 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `void vp9_idct8x8_add ( const int16_t * input , uint8_t * dest , int stride , int eob )`
- **after_sig**: `void vp9_idct8x8_add ( const tran_low_t * input , uint8_t * dest , int stride , int eob )`
```diff
--- reveal:train:6570
+++ reveal:train:8316
@@ -1,5 +1,5 @@
-void vp9_idct8x8_add ( const int16_t * input , uint8_t * dest , int stride , int eob ) {
+void vp9_idct8x8_add ( const tran_low_t * input , uint8_t * dest , int stride , int eob ) {
  if ( eob == 1 ) vp9_idct8x8_1_add ( input , dest , stride ) ;
  else if ( eob <= 12 ) vp9_idct8x8_12_add ( input , dest , stride ) ;
  else vp9_idct8x8_64_add ( input , dest , stride ) ;
  }
```

## reveal_clean_6594_11061
- **IDs**: `reveal:train:6594` -> `reveal:train:11061` | **func**: `cblk_destroy` | **project**: `debian` | **sim**: 0.8913 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (statement_added)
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
