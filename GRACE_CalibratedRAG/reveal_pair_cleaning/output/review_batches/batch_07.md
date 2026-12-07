# ReVeal Stage 1 Candidates — Batch 07/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_4954_133
- **IDs**: `reveal:train:4954` -> `reveal:train:133` | **func**: `test_rfc2231_parser` | **project**: `debian` | **sim**: 0.9868 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:4954
+++ reveal:train:133
@@ -18,8 +18,9 @@
  rfc822_parser_init ( & parser , ( const void * ) input , strlen ( input ) , NULL ) ;
  test_assert ( rfc2231_parse ( & parser , & result ) == 0 ) ;
  for ( i = 0 ;
  output [ i ] != NULL && result [ i ] != NULL ;
  i ++ ) test_assert ( strcmp ( output [ i ] , result [ i ] ) == 0 ) ;
+ rfc822_parser_deinit ( & parser ) ;
  test_assert ( output [ i ] == NULL && result [ i ] == NULL ) ;
  test_end ( ) ;
  }
```

## reveal_clean_4956_9995
- **IDs**: `reveal:train:4956` -> `reveal:train:9995` | **func**: `http_RecvPostMessage` | **project**: `debian` | **sim**: 0.9913 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (statement_added)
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

## reveal_clean_4985_12984
- **IDs**: `reveal:train:4985` -> `reveal:train:12984` | **func**: `pointerTOCLookupFn` | **project**: `chrome` | **sim**: 0.9845 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (statement_added)
- **before_sig**: `static const DataHeader * pointerTOCLookupFn ( const UDataMemory * pData , const char * name , int32_t * pLength , UErrorCode * pErrorCode )`
- **after_sig**: `static const DataHeader * U_CALLCONV pointerTOCLookupFn ( const UDataMemory * pData , const char * name , int32_t * pLength , UErrorCode * pErrorCode )`
```diff
--- reveal:train:4985
+++ reveal:train:12984
@@ -1,6 +1,7 @@
-static const DataHeader * pointerTOCLookupFn ( const UDataMemory * pData , const char * name , int32_t * pLength , UErrorCode * pErrorCode ) {
+static const DataHeader * U_CALLCONV pointerTOCLookupFn ( const UDataMemory * pData , const char * name , int32_t * pLength , UErrorCode * pErrorCode ) {
+ ( void ) pErrorCode ;
  if ( pData -> toc != NULL ) {
  const PointerTOC * toc = ( PointerTOC * ) pData -> toc ;
  int32_t number , count = ( int32_t ) toc -> count ;
  # if defined ( UDATA_DEBUG_DUMP ) for ( number = 0 ;
  number < count ;
```

## reveal_clean_5018_17114
- **IDs**: `reveal:train:5018` -> `reveal:train:17114` | **func**: `_LMBCSFromUnicode` | **project**: `chrome` | **sim**: 0.9995 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _LMBCSFromUnicode ( UConverterFromUnicodeArgs * args , UErrorCode * err )`
- **after_sig**: `static void U_CALLCONV _LMBCSFromUnicode ( UConverterFromUnicodeArgs * args , UErrorCode * err )`
```diff
--- reveal:train:5018
+++ reveal:train:17114
@@ -1,6 +1,6 @@
-static void _LMBCSFromUnicode ( UConverterFromUnicodeArgs * args , UErrorCode * err ) {
+static void U_CALLCONV _LMBCSFromUnicode ( UConverterFromUnicodeArgs * args , UErrorCode * err ) {
  ulmbcs_byte_t lastConverterIndex = 0 ;
  UChar uniChar ;
  ulmbcs_byte_t LMBCS [ ULMBCS_CHARSIZE_MAX ] ;
  ulmbcs_byte_t * pLMBCS ;
  int32_t bytes_written ;
```

## reveal_clean_5081_3132
- **IDs**: `reveal:train:5081` -> `reveal:train:3132` | **func**: `dissect_h225_CallProceeding_UUIE` | **project**: `debian` | **sim**: 0.918 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (constant_changed)
```diff
--- reveal:train:5081
+++ reveal:train:3132
@@ -2,10 +2,14 @@
   h225_packet_info * h225_pi ;
  offset = dissect_per_sequence ( tvb , offset , actx , tree , hf_index , ett_h225_CallProceeding_UUIE , CallProceeding_UUIE_sequence ) ;
   h225_pi = ( h225_packet_info * ) p_get_proto_data ( wmem_packet_scope ( ) , actx -> pinfo , proto_h225 , 0 ) ;
  if ( h225_pi != NULL ) {
  h225_pi -> cs_type = H225_CALL_PROCEDING ;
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

## reveal_clean_5089_11378
- **IDs**: `reveal:train:5089` -> `reveal:train:11378` | **func**: `_UTF16LEGetName` | **project**: `chrome` | **sim**: 0.9851 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static const char * _UTF16LEGetName ( const UConverter * cnv )`
- **after_sig**: `static const char * U_CALLCONV _UTF16LEGetName ( const UConverter * cnv )`
```diff
--- reveal:train:5089
+++ reveal:train:11378
@@ -1,6 +1,6 @@
-static const char * _UTF16LEGetName ( const UConverter * cnv ) {
+static const char * U_CALLCONV _UTF16LEGetName ( const UConverter * cnv ) {
  if ( UCNV_GET_VERSION ( cnv ) == 0 ) {
  return "UTF-16LE" ;
  }
  else {
  return "UTF-16LE,version=1" ;
```

## reveal_clean_5103_17369
- **IDs**: `reveal:train:5103` -> `reveal:train:17369` | **func**: `T_UConverter_getNextUChar_UTF32_BE` | **project**: `chrome` | **sim**: 0.998 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static UChar32 T_UConverter_getNextUChar_UTF32_BE ( UConverterToUnicodeArgs * args , UErrorCode * err )`
- **after_sig**: `static UChar32 U_CALLCONV T_UConverter_getNextUChar_UTF32_BE ( UConverterToUnicodeArgs * args , UErrorCode * err )`
```diff
--- reveal:train:5103
+++ reveal:train:17369
@@ -1,6 +1,6 @@
-static UChar32 T_UConverter_getNextUChar_UTF32_BE ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
+static UChar32 U_CALLCONV T_UConverter_getNextUChar_UTF32_BE ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
  const uint8_t * mySource ;
  UChar32 myUChar ;
  int32_t length ;
  mySource = ( const uint8_t * ) args -> source ;
  if ( mySource >= ( const uint8_t * ) args -> sourceLimit ) {
```

## reveal_clean_5104_15970
- **IDs**: `reveal:train:5104` -> `reveal:train:15970` | **func**: `vp9_pattern_search` | **project**: `chrome` | **sim**: 0.9855 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:5104
+++ reveal:train:15970
@@ -134,37 +134,37 @@
  if ( sad_list ) {
  static const MV neighbors [ 4 ] = {
  {
  0 , - 1 }
  , {
- - 1 , 0 }
+ 1 , 0 }
  , {
  0 , 1 }
  , {
- 1 , 0 }
+ - 1 , 0 }
  }
  ;
  sad_list [ 0 ] = bestsad ;
  if ( check_bounds ( x , br , bc , 1 ) ) {
  for ( i = 0 ;
  i < 4 ;
  i ++ ) {
  const MV this_mv = {
  br + neighbors [ i ] . row , bc + neighbors [ i ] . col }
  ;
- sad_list [ i + 1 ] = vfp -> sdf ( what -> buf , what -> stride , get_buf_from_mv ( in_what , & this_mv ) , in_what -> stride ) ;
+ sad_list [ i + 1 ] = vfp -> sdf ( what -> buf , what -> stride , get_buf_from_mv ( in_what , & this_mv ) , in_what -> stride ) + ( use_mvcost ? mvsad_err_cost ( x , & this_mv , & fcenter_mv , sad_per_bit ) : 0 ) ;
  }
  }
  else {
  for ( i = 0 ;
  i < 4 ;
  i ++ ) {
  const MV this_mv = {
  br + neighbors [ i ] . row , bc + neighbors [ i ] . col }
  ;
  if ( ! is_mv_in ( x , & this_mv ) ) sad_list [ i + 1 ] = INT_MAX ;
- else sad_list [ i + 1 ] = vfp -> sdf ( what -> buf , what -> stride , get_buf_from_mv ( in_what , & this_mv ) , in_what -> stride ) ;
+ else sad_list [ i + 1 ] = vfp -> sdf ( what -> buf , what -> stride , get_buf_from_mv ( in_what , & this_mv ) , in_what -> stride ) + ( use_mvcost ? mvsad_err_cost ( x , & this_mv , & fcenter_mv , sad_per_bit ) : 0 ) ;
  }
  }
  }
  best_mv -> row = br ;
  best_mv -> col = bc ;
```

## reveal_clean_5107_12342
- **IDs**: `reveal:train:5107` -> `reveal:train:12342` | **func**: `find_mv_refs_idx` | **project**: `chrome` | **sim**: 0.9899 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:5107
+++ reveal:train:12342
@@ -1,20 +1,20 @@
 static void find_mv_refs_idx ( const VP9_COMMON * cm , const MACROBLOCKD * xd , const TileInfo * const tile , MODE_INFO * mi , MV_REFERENCE_FRAME ref_frame , int_mv * mv_ref_list , int block , int mi_row , int mi_col ) {
  const int * ref_sign_bias = cm -> ref_frame_sign_bias ;
  int i , refmv_count = 0 ;
- const MODE_INFO * prev_mi = ! cm -> error_resilient_mode && cm -> prev_mi ? cm -> prev_mi_grid_visible [ mi_row * xd -> mi_stride + mi_col ] : NULL ;
- const MB_MODE_INFO * const prev_mbmi = prev_mi ? & prev_mi -> mbmi : NULL ;
+ const MODE_INFO * prev_mi = ! cm -> error_resilient_mode && cm -> prev_mi ? cm -> prev_mi [ mi_row * xd -> mi_stride + mi_col ] . src_mi : NULL ;
+ const MB_MODE_INFO * const prev_mbmi = prev_mi ? & prev_mi -> src_mi -> mbmi : NULL ;
  const POSITION * const mv_ref_search = mv_ref_blocks [ mi -> mbmi . sb_type ] ;
  int different_ref_found = 0 ;
  int context_counter = 0 ;
  vpx_memset ( mv_ref_list , 0 , sizeof ( * mv_ref_list ) * MAX_MV_REF_CANDIDATES ) ;
  for ( i = 0 ;
  i < 2 ;
  ++ i ) {
  const POSITION * const mv_ref = & mv_ref_search [ i ] ;
  if ( is_inside ( tile , mi_col , mi_row , cm -> mi_rows , mv_ref ) ) {
- const MODE_INFO * const candidate_mi = xd -> mi [ mv_ref -> col + mv_ref -> row * xd -> mi_stride ] ;
+ const MODE_INFO * const candidate_mi = xd -> mi [ mv_ref -> col + mv_ref -> row * xd -> mi_stride ] . src_mi ;
  const MB_MODE_INFO * const candidate = & candidate_mi -> mbmi ;
  context_counter += mode_2_counter [ candidate -> mode ] ;
  different_ref_found = 1 ;
  if ( candidate -> ref_frame [ 0 ] == ref_frame ) ADD_MV_REF_LIST ( get_sub_block_mv ( candidate_mi , 0 , mv_ref -> col , block ) ) ;
  else if ( candidate -> ref_frame [ 1 ] == ref_frame ) ADD_MV_REF_LIST ( get_sub_block_mv ( candidate_mi , 1 , mv_ref -> col , block ) ) ;
@@ -23,11 +23,11 @@
  for ( ;
  i < MVREF_NEIGHBOURS ;
  ++ i ) {
  const POSITION * const mv_ref = & mv_ref_search [ i ] ;
  if ( is_inside ( tile , mi_col , mi_row , cm -> mi_rows , mv_ref ) ) {
- const MB_MODE_INFO * const candidate = & xd -> mi [ mv_ref -> col + mv_ref -> row * xd -> mi_stride ] -> mbmi ;
+ const MB_MODE_INFO * const candidate = & xd -> mi [ mv_ref -> col + mv_ref -> row * xd -> mi_stride ] . src_mi -> mbmi ;
  different_ref_found = 1 ;
  if ( candidate -> ref_frame [ 0 ] == ref_frame ) ADD_MV_REF_LIST ( candidate -> mv [ 0 ] ) ;
  else if ( candidate -> ref_frame [ 1 ] == ref_frame ) ADD_MV_REF_LIST ( candidate -> mv [ 1 ] ) ;
  }
  }
@@ -39,11 +39,11 @@
  for ( i = 0 ;
  i < MVREF_NEIGHBOURS ;
  ++ i ) {
  const POSITION * mv_ref = & mv_ref_search [ i ] ;
  if ( is_inside ( tile , mi_col , mi_row , cm -> mi_rows , mv_ref ) ) {
- const MB_MODE_INFO * const candidate = & xd -> mi [ mv_ref -> col + mv_ref -> row * xd -> mi_stride ] -> mbmi ;
+ const MB_MODE_INFO * const candidate = & xd -> mi [ mv_ref -> col + mv_ref -> row * xd -> mi_stride ] . src_mi -> mbmi ;
  IF_DIFF_REF_FRAME_ADD_MV ( candidate ) ;
  }
  }
  }
  if ( prev_mbmi ) IF_DIFF_REF_FRAME_ADD_MV ( prev_mbmi ) ;
```

## reveal_clean_5110_12941
- **IDs**: `reveal:train:5110` -> `reveal:train:12941` | **func**: `evhttp_handle_request` | **project**: `chrome` | **sim**: 0.8675 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:5110
+++ reveal:train:12941
@@ -1,10 +1,18 @@
 static void evhttp_handle_request ( struct evhttp_request * req , void * arg ) {
  struct evhttp * http = arg ;
  struct evhttp_cb * cb = NULL ;
+ event_debug ( ( "%s: req->uri=%s" , __func__ , req -> uri ) ) ;
  if ( req -> uri == NULL ) {
+ event_debug ( ( "%s: bad request" , __func__ ) ) ;
+ if ( req -> evcon -> state == EVCON_DISCONNECTED ) {
+ evhttp_connection_fail ( req -> evcon , EVCON_HTTP_EOF ) ;
+ }
+ else {
+ event_debug ( ( "%s: sending error" , __func__ ) ) ;
  evhttp_send_error ( req , HTTP_BADREQUEST , "Bad Request" ) ;
+ }
  return ;
  }
  if ( ( cb = evhttp_dispatch_callback ( & http -> callbacks , req ) ) != NULL ) {
  ( * cb -> cb ) ( req , cb -> cbarg ) ;
  return ;
```

## reveal_clean_5124_14993
- **IDs**: `reveal:train:5124` -> `reveal:train:14993` | **func**: `ff_mpeg4_pred_ac` | **project**: `debian` | **sim**: 0.9976 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:5124
+++ reveal:train:14993
@@ -1,9 +1,9 @@
 void ff_mpeg4_pred_ac ( MpegEncContext * s , int16_t * block , int n , int dir ) {
  int i ;
  int16_t * ac_val , * ac_val1 ;
- int8_t * const qscale_table = s -> current_picture . f . qscale_table ;
+ int8_t * const qscale_table = s -> current_picture . qscale_table ;
  ac_val = s -> ac_val [ 0 ] [ 0 ] + s -> block_index [ n ] * 16 ;
  ac_val1 = ac_val ;
  if ( s -> ac_pred ) {
  if ( dir == 0 ) {
  const int xy = s -> mb_x - 1 + s -> mb_y * s -> mb_stride ;
```

## reveal_clean_5152_1036
- **IDs**: `reveal:train:5152` -> `reveal:train:1036` | **func**: `ff_estimate_b_frame_motion` | **project**: `debian` | **sim**: 0.9987 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:5152
+++ reveal:train:1036
@@ -5,11 +5,11 @@
  int type = 0 ;
  const int xy = mb_y * s -> mb_stride + mb_x ;
  init_ref ( c , s -> new_picture . f . data , s -> last_picture . f . data , s -> next_picture . f . data , 16 * mb_x , 16 * mb_y , 2 ) ;
  get_limits ( s , 16 * mb_x , 16 * mb_y ) ;
  c -> skip = 0 ;
- if ( s -> codec_id == AV_CODEC_ID_MPEG4 && s -> next_picture . f . mbskip_table [ xy ] ) {
+ if ( s -> codec_id == AV_CODEC_ID_MPEG4 && s -> next_picture . mbskip_table [ xy ] ) {
  int score = direct_search ( s , mb_x , mb_y ) ;
  score = ( ( unsigned ) ( score * score + 128 * 256 ) ) >> 16 ;
  c -> mc_mb_var_sum_temp += score ;
  s -> current_picture . mc_mb_var [ mb_y * s -> mb_stride + mb_x ] = score ;
  s -> mb_type [ mb_y * s -> mb_stride + mb_x ] = CANDIDATE_MB_TYPE_DIRECT0 ;
```

## reveal_clean_5173_16821
- **IDs**: `reveal:train:5173` -> `reveal:train:16821` | **func**: `com_connect` | **project**: `debian` | **sim**: 0.9913 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:5173
+++ reveal:train:16821
@@ -4,15 +4,15 @@
  int error ;
  bzero ( buff , sizeof ( buff ) ) ;
  if ( buffer ) {
  tmp = strmake ( buff , line , sizeof ( buff ) - 2 ) ;
  # ifdef EXTRA_DEBUG tmp [ 1 ] = 0 ;
- # endif tmp = get_arg ( buff , 0 ) ;
+ # endif tmp = get_arg ( buff , GET ) ;
  if ( tmp && * tmp ) {
  my_free ( current_db ) ;
  current_db = my_strdup ( tmp , MYF ( MY_WME ) ) ;
- tmp = get_arg ( buff , 1 ) ;
+ tmp = get_arg ( buff , GET_NEXT ) ;
  if ( tmp ) {
  my_free ( current_host ) ;
  current_host = my_strdup ( tmp , MYF ( MY_WME ) ) ;
  }
  }
```

## reveal_clean_5195_16581
- **IDs**: `reveal:train:5195` -> `reveal:train:16581` | **func**: `tb_invalidate_phys_page` | **project**: `debian` | **sim**: 0.9584 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:5195
+++ reveal:train:16581
@@ -1,12 +1,12 @@
 static void tb_invalidate_phys_page ( tb_page_addr_t addr , uintptr_t pc , void * puc ) {
  TranslationBlock * tb ;
  PageDesc * p ;
  int n ;
  # ifdef TARGET_HAS_PRECISE_SMC TranslationBlock * current_tb = NULL ;
- CPUArchState * env = cpu_single_env ;
- CPUState * cpu = NULL ;
+ CPUState * cpu = current_cpu ;
+ CPUArchState * env = NULL ;
  int current_tb_modified = 0 ;
  target_ulong current_pc = 0 ;
  target_ulong current_cs_base = 0 ;
  int current_flags = 0 ;
  # endif addr &= TARGET_PAGE_MASK ;
@@ -16,12 +16,12 @@
  }
  tb = p -> first_tb ;
  # ifdef TARGET_HAS_PRECISE_SMC if ( tb && pc != 0 ) {
  current_tb = tb_find_pc ( pc ) ;
  }
- if ( env != NULL ) {
- cpu = ENV_GET_CPU ( env ) ;
+ if ( cpu != NULL ) {
+ env = cpu -> env_ptr ;
  }
  # endif while ( tb != NULL ) {
  n = ( uintptr_t ) tb & 3 ;
  tb = ( TranslationBlock * ) ( ( uintptr_t ) tb & ~ 3 ) ;
  # ifdef TARGET_HAS_PRECISE_SMC if ( current_tb == tb && ( current_tb -> cflags & CF_COUNT_MASK ) != 1 ) {
```

## reveal_clean_5238_11920
- **IDs**: `reveal:train:5238` -> `reveal:train:11920` | **func**: `x_catch_free_colors` | **project**: `debian` | **sim**: 0.9189 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:5238
+++ reveal:train:11920
@@ -1,4 +1,4 @@
 int x_catch_free_colors ( Display * dpy , XErrorEvent * err ) {
- if ( err -> request_code == X_FreeColors ) return 0 ;
+ if ( err -> request_code == X_FreeColors || x_error_handler . orighandler == x_catch_free_colors ) return 0 ;
  return x_error_handler . orighandler ( dpy , err ) ;
  }
```

## reveal_clean_5244_16415
- **IDs**: `reveal:train:5244` -> `reveal:train:16415` | **func**: `com_charset` | **project**: `debian` | **sim**: 0.9924 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:5244
+++ reveal:train:16415
@@ -1,10 +1,10 @@
 static int com_charset ( String * buffer __attribute__ ( ( unused ) ) , char * line ) {
  char buff [ 256 ] , * param ;
  CHARSET_INFO * new_cs ;
  strmake_buf ( buff , line ) ;
- param = get_arg ( buff , 0 ) ;
+ param = get_arg ( buff , GET ) ;
  if ( ! param || ! * param ) {
  return put_info ( "Usage: \\C charset_name | charset charset_name" , INFO_ERROR , 0 ) ;
  }
  new_cs = get_charset_by_csname ( param , MY_CS_PRIMARY , MYF ( MY_WME ) ) ;
  if ( new_cs ) {
```

## reveal_clean_5309_3143
- **IDs**: `reveal:train:5309` -> `reveal:train:3143` | **func**: `sexp_elements_extract` | **project**: `debian` | **sim**: 0.9319 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: True (bounds_check)
- **before_sig**: `static gcry_err_code_t sexp_elements_extract ( gcry_sexp_t key_sexp , const char * element_names , gcry_mpi_t * elements , const char * algo_name )`
- **after_sig**: `static gcry_err_code_t sexp_elements_extract ( gcry_sexp_t key_sexp , const char * element_names , gcry_mpi_t * elements , const char * algo_name , int opaque )`
```diff
--- reveal:train:5309
+++ reveal:train:3143
@@ -1,15 +1,20 @@
-static gcry_err_code_t sexp_elements_extract ( gcry_sexp_t key_sexp , const char * element_names , gcry_mpi_t * elements , const char * algo_name ) {
+static gcry_err_code_t sexp_elements_extract ( gcry_sexp_t key_sexp , const char * element_names , gcry_mpi_t * elements , const char * algo_name , int opaque ) {
  gcry_err_code_t err = 0 ;
  int i , idx ;
  const char * name ;
  gcry_sexp_t list ;
  for ( name = element_names , idx = 0 ;
  * name && ! err ;
  name ++ , idx ++ ) {
  list = gcry_sexp_find_token ( key_sexp , name , 1 ) ;
  if ( ! list ) elements [ idx ] = NULL ;
+ else if ( opaque ) {
+ elements [ idx ] = _gcry_sexp_nth_opaque_mpi ( list , 1 ) ;
+ gcry_sexp_release ( list ) ;
+ if ( ! elements [ idx ] ) err = GPG_ERR_INV_OBJ ;
+ }
  else {
  elements [ idx ] = gcry_sexp_nth_mpi ( list , 1 , GCRYMPI_FMT_USG ) ;
  gcry_sexp_release ( list ) ;
  if ( ! elements [ idx ] ) err = GPG_ERR_INV_OBJ ;
  }
```

## reveal_clean_5405_7427
- **IDs**: `reveal:train:5405` -> `reveal:train:7427` | **func**: `jpc_qmfb_split_col` | **project**: `debian` | **sim**: 0.9858 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:5405
+++ reveal:train:7427
@@ -4,19 +4,19 @@
  jpc_fix_t * buf = splitbuf ;
  register jpc_fix_t * srcptr ;
  register jpc_fix_t * dstptr ;
  register int n ;
  register int m ;
- int hstartcol ;
+ int hstartrow ;
  if ( bufsize > QMFB_SPLITBUFSIZE ) {
  if ( ! ( buf = jas_alloc2 ( bufsize , sizeof ( jpc_fix_t ) ) ) ) {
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
  * dstptr = * srcptr ;
@@ -29,11 +29,11 @@
  while ( n -- > 0 ) {
  * dstptr = * srcptr ;
  dstptr += stride ;
  srcptr += stride << 1 ;
  }
- dstptr = & a [ hstartcol * stride ] ;
+ dstptr = & a [ hstartrow * stride ] ;
  srcptr = buf ;
  n = m ;
  while ( n -- > 0 ) {
  * dstptr = * srcptr ;
  dstptr += stride ;
```

## reveal_clean_5413_3960
- **IDs**: `reveal:train:5413` -> `reveal:train:3960` | **func**: `ineq_histogram_selectivity` | **project**: `debian` | **sim**: 0.9913 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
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

## reveal_clean_5420_5449
- **IDs**: `reveal:train:5420` -> `reveal:train:5449` | **func**: `_CompoundTextClose` | **project**: `chrome` | **sim**: 0.9939 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _CompoundTextClose ( UConverter * converter )`
- **after_sig**: `static void U_CALLCONV _CompoundTextClose ( UConverter * converter )`
```diff
--- reveal:train:5420
+++ reveal:train:5449
@@ -1,6 +1,6 @@
-static void _CompoundTextClose ( UConverter * converter ) {
+static void U_CALLCONV _CompoundTextClose ( UConverter * converter ) {
  UConverterDataCompoundText * myConverterData = ( UConverterDataCompoundText * ) ( converter -> extraInfo ) ;
  int32_t i ;
  if ( converter -> extraInfo != NULL ) {
  for ( i = 0 ;
  i < NUM_OF_CONVERTERS ;
```

## reveal_clean_5429_17528
- **IDs**: `reveal:train:5429` -> `reveal:train:17528` | **func**: `mode` | **project**: `debian` | **sim**: 0.9971 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (bounds_check)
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

## reveal_clean_5435_10240
- **IDs**: `reveal:train:5435` -> `reveal:train:10240` | **func**: `pnm_decode_frame` | **project**: `debian` | **sim**: 0.9854 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:5435
+++ reveal:train:10240
@@ -1,20 +1,17 @@
 static int pnm_decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
  const uint8_t * buf = avpkt -> data ;
  int buf_size = avpkt -> size ;
  PNMContext * const s = avctx -> priv_data ;
- AVFrame * picture = data ;
- AVFrame * const p = & s -> picture ;
+ AVFrame * const p = data ;
  int i , j , n , linesize , h , upgrade = 0 ;
  unsigned char * ptr ;
  int components , sample_len , ret ;
  s -> bytestream_start = s -> bytestream = buf ;
  s -> bytestream_end = buf + buf_size ;
  if ( ( ret = ff_pnm_decode_header ( avctx , s ) ) < 0 ) return ret ;
- if ( p -> data [ 0 ] ) avctx -> release_buffer ( avctx , p ) ;
- p -> reference = 0 ;
- if ( ( ret = ff_get_buffer ( avctx , p ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , p , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  p -> pict_type = AV_PICTURE_TYPE_I ;
  p -> key_frame = 1 ;
@@ -187,9 +184,8 @@
  }
  ptr += linesize ;
  }
  break ;
  }
- * picture = s -> picture ;
  * got_frame = 1 ;
  return s -> bytestream - s -> bytestream_start ;
  }
```

## reveal_clean_5457_17297
- **IDs**: `reveal:train:5457` -> `reveal:train:17297` | **func**: `message_decoder_parse_cte` | **project**: `debian` | **sim**: 0.9844 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:5457
+++ reveal:train:17297
@@ -14,7 +14,8 @@
  else if ( i_memcasecmp ( str_data ( value ) , "binary" , 6 ) == 0 ) message_cte = MESSAGE_CTE_BINARY ;
  break ;
  case 16 : if ( i_memcasecmp ( str_data ( value ) , "quoted-printable" , 16 ) == 0 ) message_cte = MESSAGE_CTE_QP ;
  break ;
  }
+ rfc822_parser_deinit ( & parser ) ;
  return message_cte ;
  }
```

## reveal_clean_5471_569
- **IDs**: `reveal:train:5471` -> `reveal:train:569` | **func**: `_UTF7ToUnicodeWithOffsets` | **project**: `chrome` | **sim**: 0.9995 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _UTF7ToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _UTF7ToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:5471
+++ reveal:train:569
@@ -1,6 +1,6 @@
-static void _UTF7ToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _UTF7ToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
  UConverter * cnv ;
  const uint8_t * source , * sourceLimit ;
  UChar * target ;
  const UChar * targetLimit ;
  int32_t * offsets ;
```

## reveal_clean_5499_5686
- **IDs**: `reveal:train:5499` -> `reveal:train:5686` | **func**: `imap_auth_gss` | **project**: `debian` | **sim**: 0.9958 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (size_clamped)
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

## reveal_clean_5535_8805
- **IDs**: `reveal:train:5535` -> `reveal:train:8805` | **func**: `execstack_continue` | **project**: `debian` | **sim**: 0.9615 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:5535
+++ reveal:train:8805
@@ -1,4 +1,4 @@
 static int execstack_continue ( i_ctx_t * i_ctx_p ) {
  os_ptr op = osp ;
- return do_execstack ( i_ctx_p , false , op ) ;
+ return do_execstack ( i_ctx_p , false , false , op ) ;
  }
```

## reveal_clean_5564_1761
- **IDs**: `reveal:train:5564` -> `reveal:train:1761` | **func**: `idct32` | **project**: `chrome` | **sim**: 0.9991 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (variable_changed)
- **before_sig**: `static void idct32 ( const int16_t * input , int16_t * output )`
- **after_sig**: `static void idct32 ( const tran_low_t * input , tran_low_t * output )`
```diff
--- reveal:train:5564
+++ reveal:train:1761
@@ -1,8 +1,8 @@
-static void idct32 ( const int16_t * input , int16_t * output ) {
- int16_t step1 [ 32 ] , step2 [ 32 ] ;
- int temp1 , temp2 ;
+static void idct32 ( const tran_low_t * input , tran_low_t * output ) {
+ tran_low_t step1 [ 32 ] , step2 [ 32 ] ;
+ tran_high_t temp1 , temp2 ;
  step1 [ 0 ] = input [ 0 ] ;
  step1 [ 1 ] = input [ 16 ] ;
  step1 [ 2 ] = input [ 8 ] ;
  step1 [ 3 ] = input [ 24 ] ;
  step1 [ 4 ] = input [ 4 ] ;
```

## reveal_clean_5593_14145
- **IDs**: `reveal:train:5593` -> `reveal:train:14145` | **func**: `X509_to_X509_REQ` | **project**: `debian` | **sim**: 0.9777 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (null_check)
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

## reveal_clean_5595_16666
- **IDs**: `reveal:train:5595` -> `reveal:train:16666` | **func**: `ieee80211_radiotap_iterator_next` | **project**: `debian` | **sim**: 0.9734 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (null_check)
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

## reveal_clean_5682_2440
- **IDs**: `reveal:train:5682` -> `reveal:train:2440` | **func**: `vp9_loop_filter_frame_mt` | **project**: `chrome` | **sim**: 0.9722 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (condition_added)
```diff
--- reveal:train:5682
+++ reveal:train:2440
@@ -3,15 +3,15 @@
  const VP9WorkerInterface * const winterface = vp9_get_worker_interface ( ) ;
  const int sb_rows = mi_cols_aligned_to_sb ( cm -> mi_rows ) >> MI_BLOCK_SIZE_LOG2 ;
  const int tile_cols = 1 << cm -> log2_tile_cols ;
  const int num_workers = MIN ( pbi -> max_threads & ~ 1 , tile_cols ) ;
  int i ;
+ if ( ! frame_filter_level ) return ;
  if ( ! lf_sync -> sync_range || cm -> last_height != cm -> height ) {
  vp9_loop_filter_dealloc ( lf_sync ) ;
- vp9_loop_filter_alloc ( cm , lf_sync , sb_rows , cm -> width ) ;
+ vp9_loop_filter_alloc ( lf_sync , cm , sb_rows , cm -> width ) ;
  }
- if ( ! frame_filter_level ) return ;
  vp9_loop_filter_frame_init ( cm , frame_filter_level ) ;
  vpx_memset ( lf_sync -> cur_sb_col , - 1 , sizeof ( * lf_sync -> cur_sb_col ) * sb_rows ) ;
  for ( i = 0 ;
  i < num_workers ;
  ++ i ) {
```

## reveal_clean_5692_390
- **IDs**: `reveal:train:5692` -> `reveal:train:390` | **func**: `event_base_loop` | **project**: `chrome` | **sim**: 0.9317 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (error_check)
```diff
--- reveal:train:5692
+++ reveal:train:390
@@ -13,10 +13,20 @@
  break ;
  }
  if ( base -> event_break ) {
  base -> event_break = 0 ;
  break ;
+ }
+ while ( event_gotsig ) {
+ event_gotsig = 0 ;
+ if ( event_sigcb ) {
+ res = ( * event_sigcb ) ( ) ;
+ if ( res == - 1 ) {
+ errno = EINTR ;
+ return ( - 1 ) ;
+ }
+ }
  }
  timeout_correct ( base , & tv ) ;
  tv_p = & tv ;
  if ( ! base -> event_count_active && ! ( flags & EVLOOP_NONBLOCK ) ) {
  timeout_next ( base , & tv_p ) ;
```

## reveal_clean_5704_3731
- **IDs**: `reveal:train:5704` -> `reveal:train:3731` | **func**: `SPL_METHOD(SplDoublyLinkedList,offsetUnset)` | **project**: `debian` | **sim**: 0.9613 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (null_check)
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

## reveal_clean_5705_9028
- **IDs**: `reveal:train:5705` -> `reveal:train:9028` | **func**: `fts_build_parse_content_type` | **project**: `debian` | **sim**: 0.9694 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:5705
+++ reveal:train:9028
@@ -8,6 +8,7 @@
  content_type = t_str_new ( 64 ) ;
  ( void ) rfc822_parse_content_type ( & parser , content_type ) ;
  ctx -> content_type = str_lcase ( i_strdup ( str_c ( content_type ) ) ) ;
  }
  T_END ;
+ rfc822_parser_deinit ( & parser ) ;
  }
```

## reveal_clean_5706_6052
- **IDs**: `reveal:train:5706` -> `reveal:train:6052` | **func**: `ff_h264_decode_mb_cabac` | **project**: `debian` | **sim**: 0.999 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:5706
+++ reveal:train:6052
@@ -10,11 +10,11 @@
  int skip ;
  if ( FRAME_MBAFF && ( h -> mb_y & 1 ) == 1 && h -> prev_mb_skipped ) skip = h -> next_mb_skipped ;
  else skip = decode_cabac_mb_skip ( h , h -> mb_x , h -> mb_y ) ;
  if ( skip ) {
  if ( FRAME_MBAFF && ( h -> mb_y & 1 ) == 0 ) {
- h -> cur_pic . f . mb_type [ mb_xy ] = MB_TYPE_SKIP ;
+ h -> cur_pic . mb_type [ mb_xy ] = MB_TYPE_SKIP ;
  h -> next_mb_skipped = decode_cabac_mb_skip ( h , h -> mb_x , h -> mb_y + 1 ) ;
  if ( ! h -> next_mb_skipped ) h -> mb_mbaff = h -> mb_field_decoding_flag = decode_cabac_field_decoding_flag ( h ) ;
  }
  decode_mb_skip ( h ) ;
  h -> cbp_table [ mb_xy ] = 0 ;
@@ -105,13 +105,13 @@
  h -> intra_pcm_ptr = ptr ;
  ptr += mb_size ;
  ff_init_cabac_decoder ( & h -> cabac , ptr , h -> cabac . bytestream_end - ptr ) ;
  h -> cbp_table [ mb_xy ] = 0xf7ef ;
  h -> chroma_pred_mode_table [ mb_xy ] = 0 ;
- h -> cur_pic . f . qscale_table [ mb_xy ] = 0 ;
+ h -> cur_pic . qscale_table [ mb_xy ] = 0 ;
  memset ( h -> non_zero_count [ mb_xy ] , 16 , 48 ) ;
- h -> cur_pic . f . mb_type [ mb_xy ] = mb_type ;
+ h -> cur_pic . mb_type [ mb_xy ] = mb_type ;
  h -> last_qscale_diff = 0 ;
  return 0 ;
  }
  fill_decode_caches ( h , mb_type ) ;
  if ( IS_INTRA ( mb_type ) ) {
@@ -410,11 +410,11 @@
  AV_WN32A ( & nnz_cache [ 4 + 8 * 0 ] , top_empty ) ;
  AV_WN32A ( & nnz_cache [ 4 + 8 * 5 ] , top_empty ) ;
  AV_WN32A ( & nnz_cache [ 4 + 8 * 10 ] , top_empty ) ;
  }
  }
- h -> cur_pic . f . mb_type [ mb_xy ] = mb_type ;
+ h -> cur_pic . mb_type [ mb_xy ] = mb_type ;
  if ( cbp || IS_INTRA16x16 ( mb_type ) ) {
  const uint8_t * scan , * scan8x8 ;
  const uint32_t * qmul ;
  if ( IS_INTERLACED ( mb_type ) ) {
  scan8x8 = h -> qscale ? h -> field_scan8x8 : h -> field_scan8x8_q0 ;
@@ -516,9 +516,9 @@
  fill_rectangle ( & h -> non_zero_count_cache [ scan8 [ 0 ] ] , 4 , 4 , 8 , 0 , 1 ) ;
  fill_rectangle ( & h -> non_zero_count_cache [ scan8 [ 16 ] ] , 4 , 4 , 8 , 0 , 1 ) ;
  fill_rectangle ( & h -> non_zero_count_cache [ scan8 [ 32 ] ] , 4 , 4 , 8 , 0 , 1 ) ;
  h -> last_qscale_diff = 0 ;
  }
- h -> cur_pic . f . qscale_table [ mb_xy ] = h -> qscale ;
+ h -> cur_pic . qscale_table [ mb_xy ] = h -> qscale ;
  write_back_non_zero_count ( h ) ;
  return 0 ;
  }
```

## reveal_clean_5794_2629
- **IDs**: `reveal:train:5794` -> `reveal:train:2629` | **func**: `ipvideo_decode_block_opcode_0x9` | **project**: `debian` | **sim**: 0.9951 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0x9 ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0x9 ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:5794
+++ reveal:train:2629
@@ -1,6 +1,6 @@
-static int ipvideo_decode_block_opcode_0x9 ( IpvideoContext * s ) {
+static int ipvideo_decode_block_opcode_0x9 ( IpvideoContext * s , AVFrame * frame ) {
  int x , y ;
  unsigned char P [ 4 ] ;
  bytestream2_get_buffer ( & s -> stream_ptr , P , 4 ) ;
  if ( P [ 0 ] <= P [ 1 ] ) {
  if ( P [ 2 ] <= P [ 3 ] ) {
```
