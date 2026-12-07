# ReVeal Stage 1 Candidates — Batch 14/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_10657_13870
- **IDs**: `reveal:train:10657` -> `reveal:train:13870` | **func**: `tgq_decode_mb` | **project**: `debian` | **sim**: 0.9858 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static void tgq_decode_mb ( TgqContext * s , int mb_y , int mb_x )`
- **after_sig**: `static void tgq_decode_mb ( TgqContext * s , AVFrame * frame , int mb_y , int mb_x )`
```diff
--- reveal:train:10657
+++ reveal:train:13870
@@ -1,17 +1,17 @@
-static void tgq_decode_mb ( TgqContext * s , int mb_y , int mb_x ) {
+static void tgq_decode_mb ( TgqContext * s , AVFrame * frame , int mb_y , int mb_x ) {
  int mode ;
  int i ;
  int8_t dc [ 6 ] ;
  mode = bytestream2_get_byte ( & s -> gb ) ;
  if ( mode > 12 ) {
  GetBitContext gb ;
  init_get_bits ( & gb , s -> gb . buffer , FFMIN ( s -> gb . buffer_end - s -> gb . buffer , mode ) * 8 ) ;
  for ( i = 0 ;
  i < 6 ;
  i ++ ) tgq_decode_block ( s , s -> block [ i ] , & gb ) ;
- tgq_idct_put_mb ( s , s -> block , mb_x , mb_y ) ;
+ tgq_idct_put_mb ( s , s -> block , frame , mb_x , mb_y ) ;
  bytestream2_skip ( & s -> gb , mode ) ;
  }
  else {
  if ( mode == 3 ) {
  memset ( dc , bytestream2_get_byte ( & s -> gb ) , 4 ) ;
@@ -30,8 +30,8 @@
  }
  }
  else {
  av_log ( s -> avctx , AV_LOG_ERROR , "unsupported mb mode %i\n" , mode ) ;
  }
- tgq_idct_put_mb_dconly ( s , mb_x , mb_y , dc ) ;
+ tgq_idct_put_mb_dconly ( s , frame , mb_x , mb_y , dc ) ;
  }
  }
```

## reveal_clean_10674_10287
- **IDs**: `reveal:train:10674` -> `reveal:train:10287` | **func**: `vp9_tokenize_sb` | **project**: `chrome` | **sim**: 0.9951 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:10674
+++ reveal:train:10287
@@ -1,9 +1,9 @@
 void vp9_tokenize_sb ( VP9_COMP * cpi , TOKENEXTRA * * t , int dry_run , BLOCK_SIZE bsize ) {
  VP9_COMMON * const cm = & cpi -> common ;
  MACROBLOCKD * const xd = & cpi -> mb . e_mbd ;
- MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] -> mbmi ;
+ MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] . src_mi -> mbmi ;
  TOKENEXTRA * t_backup = * t ;
  const int ctx = vp9_get_skip_context ( xd ) ;
  const int skip_inc = ! vp9_segfeature_active ( & cm -> seg , mbmi -> segment_id , SEG_LVL_SKIP ) ;
  struct tokenize_b_args arg = {
  cpi , xd , t }
```

## reveal_clean_10713_16760
- **IDs**: `reveal:train:10713` -> `reveal:train:16760` | **func**: `evbuffer_add` | **project**: `chrome` | **sim**: 0.9672 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (rename)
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

## reveal_clean_10722_5823
- **IDs**: `reveal:train:10722` -> `reveal:train:5823` | **func**: `ipvideo_decode_block_opcode_0x0` | **project**: `debian` | **sim**: 0.8727 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0x0 ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0x0 ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:10722
+++ reveal:train:5823
@@ -1,3 +1,3 @@
-static int ipvideo_decode_block_opcode_0x0 ( IpvideoContext * s ) {
- return copy_from ( s , & s -> last_frame , 0 , 0 ) ;
+static int ipvideo_decode_block_opcode_0x0 ( IpvideoContext * s , AVFrame * frame ) {
+ return copy_from ( s , s -> last_frame , frame , 0 , 0 ) ;
  }
```

## reveal_clean_10731_2437
- **IDs**: `reveal:train:10731` -> `reveal:train:2437` | **func**: `vp9_loop_filter_rows` | **project**: `chrome` | **sim**: 0.9907 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (variable_changed)
- **before_sig**: `void vp9_loop_filter_rows ( const YV12_BUFFER_CONFIG * frame_buffer , VP9_COMMON * cm , struct macroblockd_plane planes [ MAX_MB_PLANE ] , int start , int stop , int y_only )`
- **after_sig**: `void vp9_loop_filter_rows ( YV12_BUFFER_CONFIG * frame_buffer , VP9_COMMON * cm , struct macroblockd_plane planes [ MAX_MB_PLANE ] , int start , int stop , int y_only )`
```diff
--- reveal:train:10731
+++ reveal:train:2437
@@ -1,14 +1,14 @@
-void vp9_loop_filter_rows ( const YV12_BUFFER_CONFIG * frame_buffer , VP9_COMMON * cm , struct macroblockd_plane planes [ MAX_MB_PLANE ] , int start , int stop , int y_only ) {
+void vp9_loop_filter_rows ( YV12_BUFFER_CONFIG * frame_buffer , VP9_COMMON * cm , struct macroblockd_plane planes [ MAX_MB_PLANE ] , int start , int stop , int y_only ) {
  const int num_planes = y_only ? 1 : MAX_MB_PLANE ;
  const int use_420 = y_only || ( planes [ 1 ] . subsampling_y == 1 && planes [ 1 ] . subsampling_x == 1 ) ;
  LOOP_FILTER_MASK lfm ;
  int mi_row , mi_col ;
  for ( mi_row = start ;
  mi_row < stop ;
  mi_row += MI_BLOCK_SIZE ) {
- MODE_INFO * * mi = cm -> mi_grid_visible + mi_row * cm -> mi_stride ;
+ MODE_INFO * mi = cm -> mi + mi_row * cm -> mi_stride ;
  for ( mi_col = 0 ;
  mi_col < cm -> mi_cols ;
  mi_col += MI_BLOCK_SIZE ) {
  int plane ;
  vp9_setup_dst_planes ( planes , frame_buffer , mi_row , mi_col ) ;
```

## reveal_clean_10789_532
- **IDs**: `reveal:train:10789` -> `reveal:train:532` | **func**: `f_parser` | **project**: `debian` | **sim**: 0.9642 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:10789
+++ reveal:train:532
@@ -3,11 +3,11 @@
  Proto * tf ;
  Closure * cl ;
  struct SParser * p = cast ( struct SParser * , ud ) ;
  int c = luaZ_lookahead ( p -> z ) ;
  luaC_checkGC ( L ) ;
- tf = ( ( c == LUA_SIGNATURE [ 0 ] ) ? luaU_undump : luaY_parser ) ( L , p -> z , & p -> buff , p -> name ) ;
+ tf = ( luaY_parser ) ( L , p -> z , & p -> buff , p -> name ) ;
  cl = luaF_newLclosure ( L , tf -> nups , hvalue ( gt ( L ) ) ) ;
  cl -> l . p = tf ;
  for ( i = 0 ;
  i < tf -> nups ;
  i ++ ) cl -> l . upvals [ i ] = luaF_newupval ( L ) ;
```

## reveal_clean_10796_5732
- **IDs**: `reveal:train:10796` -> `reveal:train:5732` | **func**: `c2i_ASN1_BIT_STRING` | **project**: `debian` | **sim**: 0.9701 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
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

## reveal_clean_10817_1373
- **IDs**: `reveal:train:10817` -> `reveal:train:1373` | **func**: `dump_table` | **project**: `debian` | **sim**: 0.9978 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (call_added)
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

## reveal_clean_10825_14279
- **IDs**: `reveal:train:10825` -> `reveal:train:14279` | **func**: `nlm_register_unmatched_msg` | **project**: `debian` | **sim**: 0.9495 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:10825
+++ reveal:train:14279
@@ -7,10 +7,8 @@
  umd -> cookie_len = tvb_get_ntohl ( tvb , offset ) ;
  umd -> cookie = ( const guint8 * ) tvb_memdup ( NULL , tvb , offset + 4 , umd -> cookie_len ) ;
  old_umd = ( nlm_msg_res_unmatched_data * ) g_hash_table_lookup ( nlm_msg_res_unmatched , ( gconstpointer ) umd ) ;
  if ( old_umd ) {
  g_hash_table_remove ( nlm_msg_res_unmatched , ( gconstpointer ) old_umd ) ;
- g_free ( ( gpointer ) old_umd -> cookie ) ;
- g_free ( old_umd ) ;
  }
  g_hash_table_insert ( nlm_msg_res_unmatched , ( gpointer ) umd , ( gpointer ) umd ) ;
  }
```

## reveal_clean_10899_16480
- **IDs**: `reveal:train:10899` -> `reveal:train:16480` | **func**: `offsetTOCLookupFn` | **project**: `chrome` | **sim**: 0.9885 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (statement_added)
- **before_sig**: `static const DataHeader * offsetTOCLookupFn ( const UDataMemory * pData , const char * tocEntryName , int32_t * pLength , UErrorCode * pErrorCode )`
- **after_sig**: `static const DataHeader * U_CALLCONV offsetTOCLookupFn ( const UDataMemory * pData , const char * tocEntryName , int32_t * pLength , UErrorCode * pErrorCode )`
```diff
--- reveal:train:10899
+++ reveal:train:16480
@@ -1,6 +1,7 @@
-static const DataHeader * offsetTOCLookupFn ( const UDataMemory * pData , const char * tocEntryName , int32_t * pLength , UErrorCode * pErrorCode ) {
+static const DataHeader * U_CALLCONV offsetTOCLookupFn ( const UDataMemory * pData , const char * tocEntryName , int32_t * pLength , UErrorCode * pErrorCode ) {
+ ( void ) pErrorCode ;
  const UDataOffsetTOC * toc = ( UDataOffsetTOC * ) pData -> toc ;
  if ( toc != NULL ) {
  const char * base = ( const char * ) toc ;
  int32_t number , count = ( int32_t ) toc -> count ;
  # if defined ( UDATA_DEBUG_DUMP ) for ( number = 0 ;
```

## reveal_clean_10903_11111
- **IDs**: `reveal:train:10903` -> `reveal:train:11111` | **func**: `BIO_vprintf` | **project**: `debian` | **sim**: 0.951 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (resource_release)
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

## reveal_clean_10914_7982
- **IDs**: `reveal:train:10914` -> `reveal:train:7982` | **func**: `write_mb_modes_kf` | **project**: `chrome` | **sim**: 0.9864 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (code_modified)
- **before_sig**: `static void write_mb_modes_kf ( const VP9_COMMON * cm , const MACROBLOCKD * xd , MODE_INFO * * mi_8x8 , vp9_writer * w )`
- **after_sig**: `static void write_mb_modes_kf ( const VP9_COMMON * cm , const MACROBLOCKD * xd , MODE_INFO * mi_8x8 , vp9_writer * w )`
```diff
--- reveal:train:10914
+++ reveal:train:7982
@@ -1,10 +1,10 @@
-static void write_mb_modes_kf ( const VP9_COMMON * cm , const MACROBLOCKD * xd , MODE_INFO * * mi_8x8 , vp9_writer * w ) {
+static void write_mb_modes_kf ( const VP9_COMMON * cm , const MACROBLOCKD * xd , MODE_INFO * mi_8x8 , vp9_writer * w ) {
  const struct segmentation * const seg = & cm -> seg ;
- const MODE_INFO * const mi = mi_8x8 [ 0 ] ;
- const MODE_INFO * const above_mi = mi_8x8 [ - xd -> mi_stride ] ;
- const MODE_INFO * const left_mi = xd -> left_available ? mi_8x8 [ - 1 ] : NULL ;
+ const MODE_INFO * const mi = mi_8x8 ;
+ const MODE_INFO * const above_mi = mi_8x8 [ - xd -> mi_stride ] . src_mi ;
+ const MODE_INFO * const left_mi = xd -> left_available ? mi_8x8 [ - 1 ] . src_mi : NULL ;
  const MB_MODE_INFO * const mbmi = & mi -> mbmi ;
  const BLOCK_SIZE bsize = mbmi -> sb_type ;
  if ( seg -> update_map ) write_segment_id ( w , seg , mbmi -> segment_id ) ;
  write_skip ( cm , xd , mbmi -> segment_id , mi , w ) ;
  if ( bsize >= BLOCK_8X8 && cm -> tx_mode == TX_MODE_SELECT ) write_selected_tx_size ( cm , xd , mbmi -> tx_size , bsize , w ) ;
```

## reveal_clean_10934_14838
- **IDs**: `reveal:train:10934` -> `reveal:train:14838` | **func**: `parse_CPropertyRestriction` | **project**: `debian` | **sim**: 0.9864 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int parse_CPropertyRestriction ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CPropertyRestriction * v , const char * fmt , ... )`
- **after_sig**: `static int parse_CPropertyRestriction ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CPropertyRestriction * v , con`
```diff
--- reveal:train:10934
+++ reveal:train:14838
@@ -1,6 +1,6 @@
-static int parse_CPropertyRestriction ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CPropertyRestriction * v , const char * fmt , ... ) {
+static int parse_CPropertyRestriction ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CPropertyRestriction * v , const char * fmt , ... ) {
  proto_tree * tree ;
  proto_item * item ;
  const char * txt , * str = NULL ;
  va_list ap ;
  va_start ( ap , fmt ) ;
@@ -8,11 +8,11 @@
  va_end ( ap ) ;
  tree = proto_tree_add_subtree ( parent_tree , tvb , offset , 0 , ett_CPropertyRestriction , & item , txt ) ;
  offset = parse_relop ( tvb , offset , tree , & v -> relop , & str ) ;
  proto_item_append_text ( item , " Op: %s" , str ) ;
  offset = parse_CFullPropSpec ( tvb , offset , tree , pad_tree , & v -> property , "Property" ) ;
- offset = parse_CBaseStorageVariant ( tvb , offset , tree , pad_tree , & v -> prval , "prval" ) ;
+ offset = parse_CBaseStorageVariant ( tvb , pinfo , offset , tree , pad_tree , & v -> prval , "prval" ) ;
  offset = parse_padding ( tvb , offset , 4 , pad_tree , "padding_lcid" ) ;
  v -> lcid = tvb_get_letohl ( tvb , offset ) ;
  offset = parse_lcid ( tvb , offset , tree , "lcid" ) ;
  proto_item_set_end ( item , tvb , offset ) ;
  return offset ;
```

## reveal_clean_10936_3081
- **IDs**: `reveal:train:10936` -> `reveal:train:3081` | **func**: `vp9_init_plane_quantizers` | **project**: `chrome` | **sim**: 0.9983 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:10936
+++ reveal:train:3081
@@ -1,10 +1,10 @@
 void vp9_init_plane_quantizers ( VP9_COMP * cpi , MACROBLOCK * x ) {
  const VP9_COMMON * const cm = & cpi -> common ;
  MACROBLOCKD * const xd = & x -> e_mbd ;
  QUANTS * const quants = & cpi -> quants ;
- const int segment_id = xd -> mi [ 0 ] -> mbmi . segment_id ;
+ const int segment_id = xd -> mi [ 0 ] . src_mi -> mbmi . segment_id ;
  const int qindex = vp9_get_qindex ( & cm -> seg , segment_id , cm -> base_qindex ) ;
  const int rdmult = vp9_compute_rd_mult ( cpi , qindex + cm -> y_dc_delta_q ) ;
  const int zbin = cpi -> zbin_mode_boost ;
  int i ;
  x -> plane [ 0 ] . quant = quants -> y_quant [ qindex ] ;
```

## reveal_clean_10959_15146
- **IDs**: `reveal:train:10959` -> `reveal:train:15146` | **func**: `_ISCII_SafeClone` | **project**: `chrome` | **sim**: 0.9958 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static UConverter * _ISCII_SafeClone ( const UConverter * cnv , void * stackBuffer , int32_t * pBufferSize , UErrorCode * status )`
- **after_sig**: `static UConverter * U_CALLCONV _ISCII_SafeClone ( const UConverter * cnv , void * stackBuffer , int32_t * pBufferSize , UErrorCode * status )`
```diff
--- reveal:train:10959
+++ reveal:train:15146
@@ -1,6 +1,6 @@
-static UConverter * _ISCII_SafeClone ( const UConverter * cnv , void * stackBuffer , int32_t * pBufferSize , UErrorCode * status ) {
+static UConverter * U_CALLCONV _ISCII_SafeClone ( const UConverter * cnv , void * stackBuffer , int32_t * pBufferSize , UErrorCode * status ) {
  struct cloneISCIIStruct * localClone ;
  int32_t bufferSizeNeeded = sizeof ( struct cloneISCIIStruct ) ;
  if ( U_FAILURE ( * status ) ) {
  return 0 ;
  }
```

## reveal_clean_11050_12807
- **IDs**: `reveal:train:11050` -> `reveal:train:12807` | **func**: `Curl_auth_create_plain_message` | **project**: `debian` | **sim**: 0.9949 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (constant_changed)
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

## reveal_clean_11067_4288
- **IDs**: `reveal:train:11067` -> `reveal:train:4288` | **func**: `read_gif` | **project**: `debian` | **sim**: 0.997 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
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

## reveal_clean_11088_9929
- **IDs**: `reveal:train:11088` -> `reveal:train:9929` | **func**: `_HZ_GetUnicodeSet` | **project**: `chrome` | **sim**: 0.9919 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _HZ_GetUnicodeSet ( const UConverter * cnv , const USetAdder * sa , UConverterUnicodeSet which , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _HZ_GetUnicodeSet ( const UConverter * cnv , const USetAdder * sa , UConverterUnicodeSet which , UErrorCode * pErrorCode )`
```diff
--- reveal:train:11088
+++ reveal:train:9929
@@ -1,4 +1,4 @@
-static void _HZ_GetUnicodeSet ( const UConverter * cnv , const USetAdder * sa , UConverterUnicodeSet which , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _HZ_GetUnicodeSet ( const UConverter * cnv , const USetAdder * sa , UConverterUnicodeSet which , UErrorCode * pErrorCode ) {
  sa -> addRange ( sa -> set , 0 , 0x7f ) ;
  ucnv_MBCSGetFilteredUnicodeSetForUnicode ( ( ( UConverterDataHZ * ) cnv -> extraInfo ) -> gbConverter -> sharedData , sa , which , UCNV_SET_FILTER_HZ , pErrorCode ) ;
  }
```

## reveal_clean_11125_10646
- **IDs**: `reveal:train:11125` -> `reveal:train:10646` | **func**: `logcat_log` | **project**: `debian` | **sim**: 0.9843 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (variable_changed)
- **before_sig**: `static gchar * logcat_log ( const struct dumper_t * dumper , guint32 seconds , gint microseconds , gint pid , gint tid , gchar priority , const gchar * tag , const gchar * log )`
- **after_sig**: `static gchar * logcat_log ( const struct dumper_t * dumper , guint32 seconds , gint milliseconds , gint pid , gint tid , gchar priority , const gchar * tag , const gchar * log )`
```diff
--- reveal:train:11125
+++ reveal:train:10646
@@ -1,18 +1,18 @@
-static gchar * logcat_log ( const struct dumper_t * dumper , guint32 seconds , gint microseconds , gint pid , gint tid , gchar priority , const gchar * tag , const gchar * log ) {
+static gchar * logcat_log ( const struct dumper_t * dumper , guint32 seconds , gint milliseconds , gint pid , gint tid , gchar priority , const gchar * tag , const gchar * log ) {
  gchar time_buffer [ 15 ] ;
  time_t datetime ;
  datetime = ( time_t ) seconds ;
  switch ( dumper -> type ) {
  case DUMP_BRIEF : return g_strdup_printf ( "%c/%-8s(%5i): %s\n" , priority , tag , pid , log ) ;
  case DUMP_PROCESS : return g_strdup_printf ( "%c(%5i) %s (%s)\n" , priority , pid , log , "" ) ;
  case DUMP_TAG : return g_strdup_printf ( "%c/%-8s: %s\n" , priority , tag , log ) ;
  case DUMP_THREAD : return g_strdup_printf ( "%c(%5i:0x%02x) %s\n" , priority , pid , tid , log ) ;
  case DUMP_TIME : strftime ( time_buffer , sizeof ( time_buffer ) , "%m-%d %H:%M:%S" , gmtime ( & datetime ) ) ;
- return g_strdup_printf ( "%s.%03i %c/%-8s(%5i): %s\n" , time_buffer , microseconds , priority , tag , pid , log ) ;
+ return g_strdup_printf ( "%s.%03i %c/%-8s(%5i): %s\n" , time_buffer , milliseconds , priority , tag , pid , log ) ;
  case DUMP_THREADTIME : strftime ( time_buffer , sizeof ( time_buffer ) , "%m-%d %H:%M:%S" , gmtime ( & datetime ) ) ;
- return g_strdup_printf ( "%s.%03i %5i %5i %c %-8s: %s\n" , time_buffer , microseconds , pid , tid , priority , tag , log ) ;
+ return g_strdup_printf ( "%s.%03i %5i %5i %c %-8s: %s\n" , time_buffer , milliseconds , pid , tid , priority , tag , log ) ;
  case DUMP_LONG : strftime ( time_buffer , sizeof ( time_buffer ) , "%m-%d %H:%M:%S" , gmtime ( & datetime ) ) ;
- return g_strdup_printf ( "[ %s.%03i %5i:0x%02x %c/%s ]\n%s\n\n" , time_buffer , microseconds , pid , tid , priority , tag , log ) ;
+ return g_strdup_printf ( "[ %s.%03i %5i:0x%02x %c/%s ]\n%s\n\n" , time_buffer , milliseconds , pid , tid , priority , tag , log ) ;
  default : return NULL ;
  }
  }
```

## reveal_clean_11129_12740
- **IDs**: `reveal:train:11129` -> `reveal:train:12740` | **func**: `de_mid` | **project**: `debian` | **sim**: 0.9973 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (statement_removed)
```diff
--- reveal:train:11129
+++ reveal:train:12740
@@ -39,13 +39,12 @@
  }
  break ;
  case 2 : proto_tree_add_uint_format_value ( tree , hf_gsm_a_identity_digit1 , tvb , curr_offset , 1 , oct , "%c" , Dgt1_9_bcd . out [ ( oct & 0xf0 ) >> 4 ] ) ;
  proto_tree_add_item ( tree , hf_gsm_a_odd_even_ind , tvb , curr_offset , 1 , ENC_BIG_ENDIAN ) ;
  proto_tree_add_item ( tree , hf_gsm_a_mobile_identity_type , tvb , curr_offset , 1 , ENC_BIG_ENDIAN ) ;
- curr_offset ++ ;
  if ( curr_offset - offset >= len ) return ( curr_offset - offset ) ;
- digit_str = tvb_bcd_dig_to_wmem_packet_str ( tvb , curr_offset , len - ( curr_offset - offset ) , NULL , FALSE ) ;
+ digit_str = tvb_bcd_dig_to_wmem_packet_str ( tvb , curr_offset , len - ( curr_offset - offset ) , NULL , TRUE ) ;
  proto_tree_add_string_format ( tree , hf_gsm_a_imei , tvb , curr_offset , len - ( curr_offset - offset ) , digit_str , "BCD Digits: %s" , digit_str ) ;
  if ( add_string ) g_snprintf ( add_string , string_len , " - IMEI (%s)" , digit_str ) ;
  curr_offset += len - ( curr_offset - offset ) ;
  break ;
  case 4 : proto_tree_add_item ( tree , hf_gsm_a_unused , tvb , curr_offset , 1 , ENC_BIG_ENDIAN ) ;
```

## reveal_clean_11136_12263
- **IDs**: `reveal:train:11136` -> `reveal:train:12263` | **func**: `BN_MASK` | **project**: `debian` | **sim**: 0.9885 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (condition_strengthened)
```diff
--- reveal:train:11136
+++ reveal:train:12263
@@ -137,10 +137,11 @@
  int BN_asc2bn ( BIGNUM * * a , const char * str ) ;
  int BN_gcd ( BIGNUM * r , const BIGNUM * a , const BIGNUM * b , BN_CTX * ctx ) ;
  int BN_kronecker ( const BIGNUM * a , const BIGNUM * b , BN_CTX * ctx ) ;
  BIGNUM * BN_mod_inverse ( BIGNUM * ret , const BIGNUM * a , const BIGNUM * n , BN_CTX * ctx ) ;
  BIGNUM * BN_mod_sqrt ( BIGNUM * ret , const BIGNUM * a , const BIGNUM * n , BN_CTX * ctx ) ;
+ void BN_consttime_swap ( BN_ULONG swap , BIGNUM * a , BIGNUM * b , int nwords ) ;
  # ifndef OPENSSL_NO_DEPRECATED BIGNUM * BN_generate_prime ( BIGNUM * ret , int bits , int safe , const BIGNUM * add , const BIGNUM * rem , void ( * callback ) ( int , int , void * ) , void * cb_arg ) ;
  int BN_is_prime ( const BIGNUM * p , int nchecks , void ( * callback ) ( int , int , void * ) , BN_CTX * ctx , void * cb_arg ) ;
  int BN_is_prime_fasttest ( const BIGNUM * p , int nchecks , void ( * callback ) ( int , int , void * ) , BN_CTX * ctx , void * cb_arg , int do_trial_division ) ;
  # endif int BN_generate_prime_ex ( BIGNUM * ret , int bits , int safe , const BIGNUM * add , const BIGNUM * rem , BN_GENCB * cb ) ;
  int BN_is_prime_ex ( const BIGNUM * p , int nchecks , BN_CTX * ctx , BN_GENCB * cb ) ;
@@ -227,11 +228,15 @@
  \ if ( _bnum2 != NULL ) {
  \ assert ( ( _bnum2 -> top == 0 ) || \ ( _bnum2 -> d [ _bnum2 -> top - 1 ] != 0 ) ) ;
  \ bn_pollute ( _bnum2 ) ;
  \ }
  \ }
- while ( 0 ) # define bn_fix_top ( a ) bn_check_top ( a ) # else # define bn_pollute ( a ) # define bn_check_top ( a ) # define bn_fix_top ( a ) bn_correct_top ( a ) # endif # define bn_correct_top ( a ) \ {
+ while ( 0 ) # define bn_fix_top ( a ) bn_check_top ( a ) # define bn_check_size ( bn , bits ) bn_wcheck_size ( bn , ( ( bits + BN_BITS2 - 1 ) ) / BN_BITS2 ) # define bn_wcheck_size ( bn , words ) \ do {
+ \ const BIGNUM * _bnum2 = ( bn ) ;
+ \ assert ( words <= ( _bnum2 ) -> dmax && words >= ( _bnum2 ) -> top ) ;
+ \ }
+ while ( 0 ) # else # define bn_pollute ( a ) # define bn_check_top ( a ) # define bn_fix_top ( a ) bn_correct_top ( a ) # define bn_check_size ( bn , bits ) # define bn_wcheck_size ( bn , words ) # endif # define bn_correct_top ( a ) \ {
  \ BN_ULONG * ftl ;
  \ int tmp_top = ( a ) -> top ;
  \ if ( tmp_top > 0 ) \ {
  \ for ( ftl = & ( ( a ) -> d [ tmp_top - 1 ] ) ;
  tmp_top > 0 ;
```

## reveal_clean_11145_4576
- **IDs**: `reveal:train:11145` -> `reveal:train:4576` | **func**: `sunrast_decode_frame` | **project**: `debian` | **sim**: 0.9706 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:11145
+++ reveal:train:4576
@@ -1,11 +1,9 @@
 static int sunrast_decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
  const uint8_t * buf = avpkt -> data ;
  const uint8_t * buf_end = avpkt -> data + avpkt -> size ;
- SUNRASTContext * const s = avctx -> priv_data ;
- AVFrame * picture = data ;
- AVFrame * const p = & s -> picture ;
+ AVFrame * const p = data ;
  unsigned int w , h , depth , type , maptype , maplength , stride , x , y , len , alen ;
  uint8_t * ptr ;
  const uint8_t * bufstart = buf ;
  int ret ;
  if ( avpkt -> size < 32 ) return AVERROR_INVALIDDATA ;
@@ -48,13 +46,12 @@
  case 24 : avctx -> pix_fmt = ( type == RT_FORMAT_RGB ) ? AV_PIX_FMT_RGB24 : AV_PIX_FMT_BGR24 ;
  break ;
  default : av_log ( avctx , AV_LOG_ERROR , "invalid depth\n" ) ;
  return AVERROR_INVALIDDATA ;
  }
- if ( p -> data [ 0 ] ) avctx -> release_buffer ( avctx , p ) ;
  if ( w != avctx -> width || h != avctx -> height ) avcodec_set_dimensions ( avctx , w , h ) ;
- if ( ( ret = ff_get_buffer ( avctx , p ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , p , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  p -> pict_type = AV_PICTURE_TYPE_I ;
  if ( buf_end - buf < maplength ) return AVERROR_INVALIDDATA ;
@@ -106,9 +103,8 @@
  memcpy ( ptr , buf , len ) ;
  ptr += stride ;
  buf += alen ;
  }
  }
- * picture = s -> picture ;
  * got_frame = 1 ;
  return buf - bufstart ;
  }
```

## reveal_clean_11159_11712
- **IDs**: `reveal:train:11159` -> `reveal:train:11712` | **func**: `hb_icu_get_unicode_funcs` | **project**: `chrome` | **sim**: 0.9831 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:11159
+++ reveal:train:11712
@@ -4,9 +4,9 @@
  # define HB_UNICODE_FUNC_IMPLEMENT ( name ) hb_icu_unicode_ ## name , HB_UNICODE_FUNCS_IMPLEMENT_CALLBACKS # undef HB_UNICODE_FUNC_IMPLEMENT }
  }
  ;
  # if U_ICU_VERSION_MAJOR_NUM >= 49 if ( ! hb_atomic_ptr_get ( & normalizer ) ) {
  UErrorCode icu_err = U_ZERO_ERROR ;
- hb_atomic_ptr_cmpexch ( & normalizer , NULL , unorm2_getNFCInstance ( & icu_err ) ) ;
+ ( void ) hb_atomic_ptr_cmpexch ( & normalizer , NULL , unorm2_getNFCInstance ( & icu_err ) ) ;
  }
  # endif return const_cast < hb_unicode_funcs_t * > ( & _hb_icu_unicode_funcs ) ;
  }
```

## reveal_clean_11166_1383
- **IDs**: `reveal:train:11166` -> `reveal:train:1383` | **func**: `fixDirToTreePath` | **project**: `chrome` | **sim**: 0.9772 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:11166
+++ reveal:train:1383
@@ -1,6 +1,7 @@
 static void fixDirToTreePath ( char * s ) {
+ ( void ) s ;
  # if ( U_FILE_SEP_CHAR != U_TREE_ENTRY_SEP_CHAR ) || ( ( U_FILE_ALT_SEP_CHAR != U_FILE_SEP_CHAR ) && ( U_FILE_ALT_SEP_CHAR != U_TREE_ENTRY_SEP_CHAR ) ) char * t ;
  # endif # if ( U_FILE_SEP_CHAR != U_TREE_ENTRY_SEP_CHAR ) for ( t = s ;
  t = uprv_strchr ( t , U_FILE_SEP_CHAR ) ;
  ) {
  * t = U_TREE_ENTRY_SEP_CHAR ;
```

## reveal_clean_11222_15370
- **IDs**: `reveal:train:11222` -> `reveal:train:15370` | **func**: `_evdns_nameserver_add_impl` | **project**: `chrome` | **sim**: 0.9896 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:11222
+++ reveal:train:15370
@@ -16,10 +16,11 @@
  ns -> socket = socket ( PF_INET , SOCK_DGRAM , 0 ) ;
  if ( ns -> socket < 0 ) {
  err = 1 ;
  goto out1 ;
  }
+ FD_CLOSEONEXEC ( ns -> socket ) ;
  evutil_make_socket_nonblocking ( ns -> socket ) ;
  ns -> address = address ;
  ns -> port = htons ( port ) ;
  ns -> state = 1 ;
  event_set ( & ns -> event , ns -> socket , EV_READ | EV_PERSIST , nameserver_ready_callback , ns ) ;
```

## reveal_clean_11223_11896
- **IDs**: `reveal:train:11223` -> `reveal:train:11896` | **func**: `_evsignal_set_handler` | **project**: `chrome` | **sim**: 0.9749 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (statement_added)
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

## reveal_clean_11243_477
- **IDs**: `reveal:train:11243` -> `reveal:train:477` | **func**: `udpv6_queue_rcv_skb` | **project**: `debian` | **sim**: 0.9956 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:11243
+++ reveal:train:477
@@ -14,11 +14,11 @@
  }
  }
  if ( sk -> sk_filter ) {
  if ( udp_lib_checksum_complete ( skb ) ) goto drop ;
  }
- if ( ( rc = sock_queue_rcv_skb ( sk , skb ) ) < 0 ) {
+ if ( ( rc = ip_queue_rcv_skb ( sk , skb ) ) < 0 ) {
  if ( rc == - ENOMEM ) UDP6_INC_STATS_BH ( sock_net ( sk ) , UDP_MIB_RCVBUFERRORS , is_udplite ) ;
  goto drop_no_sk_drops_inc ;
  }
  return 0 ;
  drop : atomic_inc ( & sk -> sk_drops ) ;
```

## reveal_clean_11274_13017
- **IDs**: `reveal:train:11274` -> `reveal:train:13017` | **func**: `main` | **project**: `debian` | **sim**: 0.9786 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:11274
+++ reveal:train:13017
@@ -19,10 +19,14 @@
  else {
  int fd ;
  for ( i = 0 ;
  globfile [ i ] ;
  ++ i ) if ( ( fd = creat ( globfile [ i ] , S_IRUSR | S_IWUSR ) ) == - 1 || close ( fd ) ) return - 1 ;
+ }
+ if ( __app_register_atfork ( register_fork , NULL , NULL ) != 0 ) {
+ printf ( "Failed to register fork handler.\n" ) ;
+ return - 1 ;
  }
  for ( test = 0 ;
  test_case [ test ] . retval != - 1 ;
  test ++ ) if ( testit ( & test_case [ test ] ) ) ++ fail ;
  pw = getpwnam ( "root" ) ;
```

## reveal_clean_11277_3949
- **IDs**: `reveal:train:11277` -> `reveal:train:3949` | **func**: `binkb_decode_plane` | **project**: `debian` | **sim**: 0.9906 | **n_edits**: 6 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int binkb_decode_plane ( BinkContext * c , GetBitContext * gb , int plane_idx , int is_key , int is_chroma )`
- **after_sig**: `static int binkb_decode_plane ( BinkContext * c , AVFrame * frame , GetBitContext * gb , int plane_idx , int is_key , int is_chroma )`
```diff
--- reveal:train:11277
+++ reveal:train:3949
@@ -1,6 +1,6 @@
-static int binkb_decode_plane ( BinkContext * c , GetBitContext * gb , int plane_idx , int is_key , int is_chroma ) {
+static int binkb_decode_plane ( BinkContext * c , AVFrame * frame , GetBitContext * gb , int plane_idx , int is_key , int is_chroma ) {
  int blk , ret ;
  int i , j , bx , by ;
  uint8_t * dst , * ref , * ref_start , * ref_end ;
  int v , col [ 2 ] ;
  const uint8_t * scan ;
@@ -8,16 +8,16 @@
  LOCAL_ALIGNED_16 ( int16_t , block , [ 64 ] ) ;
  LOCAL_ALIGNED_16 ( int32_t , dctblock , [ 64 ] ) ;
  int coordmap [ 64 ] ;
  int ybias = is_key ? - 15 : 0 ;
  int qp ;
- const int stride = c -> pic -> linesize [ plane_idx ] ;
+ const int stride = frame -> linesize [ plane_idx ] ;
  int bw = is_chroma ? ( c -> avctx -> width + 15 ) >> 4 : ( c -> avctx -> width + 7 ) >> 3 ;
  int bh = is_chroma ? ( c -> avctx -> height + 15 ) >> 4 : ( c -> avctx -> height + 7 ) >> 3 ;
  binkb_init_bundles ( c ) ;
- ref_start = c -> pic -> data [ plane_idx ] ;
- ref_end = c -> pic -> data [ plane_idx ] + ( bh * c -> pic -> linesize [ plane_idx ] + bw ) * 8 ;
+ ref_start = frame -> data [ plane_idx ] ;
+ ref_end = frame -> data [ plane_idx ] + ( bh * frame -> linesize [ plane_idx ] + bw ) * 8 ;
  for ( i = 0 ;
  i < 64 ;
  i ++ ) coordmap [ i ] = ( i & 7 ) + ( i >> 3 ) * stride ;
  for ( by = 0 ;
  by < bh ;
@@ -25,11 +25,11 @@
  for ( i = 0 ;
  i < BINKB_NB_SRC ;
  i ++ ) {
  if ( ( ret = binkb_read_bundle ( c , gb , i ) ) < 0 ) return ret ;
  }
- dst = c -> pic -> data [ plane_idx ] + 8 * by * stride ;
+ dst = frame -> data [ plane_idx ] + 8 * by * stride ;
  for ( bx = 0 ;
  bx < bw ;
  bx ++ , dst += 8 ) {
  blk = binkb_get_value ( c , BINKB_SRC_BLOCK_TYPES ) ;
  switch ( blk ) {
```

## reveal_clean_11293_7623
- **IDs**: `reveal:train:11293` -> `reveal:train:7623` | **func**: `resolv_conf_parse_line` | **project**: `chrome` | **sim**: 0.9961 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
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

## reveal_clean_11297_10144
- **IDs**: `reveal:train:11297` -> `reveal:train:10144` | **func**: `BN_MASK` | **project**: `debian` | **sim**: 0.9886 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:11297
+++ reveal:train:10144
@@ -137,10 +137,11 @@
  int BN_asc2bn ( BIGNUM * * a , const char * str ) ;
  int BN_gcd ( BIGNUM * r , const BIGNUM * a , const BIGNUM * b , BN_CTX * ctx ) ;
  int BN_kronecker ( const BIGNUM * a , const BIGNUM * b , BN_CTX * ctx ) ;
  BIGNUM * BN_mod_inverse ( BIGNUM * ret , const BIGNUM * a , const BIGNUM * n , BN_CTX * ctx ) ;
  BIGNUM * BN_mod_sqrt ( BIGNUM * ret , const BIGNUM * a , const BIGNUM * n , BN_CTX * ctx ) ;
+ void BN_consttime_swap ( BN_ULONG swap , BIGNUM * a , BIGNUM * b , int nwords ) ;
  # ifndef OPENSSL_NO_DEPRECATED BIGNUM * BN_generate_prime ( BIGNUM * ret , int bits , int safe , const BIGNUM * add , const BIGNUM * rem , void ( * callback ) ( int , int , void * ) , void * cb_arg ) ;
  int BN_is_prime ( const BIGNUM * p , int nchecks , void ( * callback ) ( int , int , void * ) , BN_CTX * ctx , void * cb_arg ) ;
  int BN_is_prime_fasttest ( const BIGNUM * p , int nchecks , void ( * callback ) ( int , int , void * ) , BN_CTX * ctx , void * cb_arg , int do_trial_division ) ;
  # endif int BN_generate_prime_ex ( BIGNUM * ret , int bits , int safe , const BIGNUM * add , const BIGNUM * rem , BN_GENCB * cb ) ;
  int BN_is_prime_ex ( const BIGNUM * p , int nchecks , BN_CTX * ctx , BN_GENCB * cb ) ;
@@ -227,11 +228,15 @@
  \ if ( _bnum2 != NULL ) {
  \ assert ( ( _bnum2 -> top == 0 ) || \ ( _bnum2 -> d [ _bnum2 -> top - 1 ] != 0 ) ) ;
  \ bn_pollute ( _bnum2 ) ;
  \ }
  \ }
- while ( 0 ) # define bn_fix_top ( a ) bn_check_top ( a ) # else # define bn_pollute ( a ) # define bn_check_top ( a ) # define bn_fix_top ( a ) bn_correct_top ( a ) # endif # define bn_correct_top ( a ) \ {
+ while ( 0 ) # define bn_fix_top ( a ) bn_check_top ( a ) # define bn_check_size ( bn , bits ) bn_wcheck_size ( bn , ( ( bits + BN_BITS2 - 1 ) ) / BN_BITS2 ) # define bn_wcheck_size ( bn , words ) \ do {
+ \ const BIGNUM * _bnum2 = ( bn ) ;
+ \ assert ( words <= ( _bnum2 ) -> dmax && words >= ( _bnum2 ) -> top ) ;
+ \ }
+ while ( 0 ) # else # define bn_pollute ( a ) # define bn_check_top ( a ) # define bn_fix_top ( a ) bn_correct_top ( a ) # define bn_check_size ( bn , bits ) # define bn_wcheck_size ( bn , words ) # endif # define bn_correct_top ( a ) \ {
  \ BN_ULONG * ftl ;
  \ int tmp_top = ( a ) -> top ;
  \ if ( tmp_top > 0 ) \ {
  \ for ( ftl = & ( ( a ) -> d [ tmp_top - 1 ] ) ;
  tmp_top > 0 ;
```

## reveal_clean_11328_12269
- **IDs**: `reveal:train:11328` -> `reveal:train:12269` | **func**: `dissct_rsl_ipaccess_msg` | **project**: `debian` | **sim**: 0.9959 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (statement_removed)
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

## reveal_clean_11355_15850
- **IDs**: `reveal:train:11355` -> `reveal:train:15850` | **func**: `calc_arraycontsel` | **project**: `debian` | **sim**: 0.987 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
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

## reveal_clean_11376_12451
- **IDs**: `reveal:train:11376` -> `reveal:train:12451` | **func**: `set_indic_properties` | **project**: `chrome` | **sim**: 0.9956 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_target_changed)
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

## reveal_clean_11387_17751
- **IDs**: `reveal:train:11387` -> `reveal:train:17751` | **func**: `decode_frame_header` | **project**: `debian` | **sim**: 0.9905 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:11387
+++ reveal:train:17751
@@ -37,15 +37,15 @@
  if ( ! ctx -> frame_type ) ff_init_scantable ( ctx -> dsp . idct_permutation , & ctx -> scantable , ff_prores_progressive_scan ) ;
  else ff_init_scantable ( ctx -> dsp . idct_permutation , & ctx -> scantable , ff_prores_interlaced_scan ) ;
  ctx -> scantable_type = ctx -> frame_type ;
  }
  if ( ctx -> frame_type ) {
- ctx -> picture . interlaced_frame = 1 ;
- ctx -> picture . top_field_first = ctx -> frame_type & 1 ;
+ ctx -> frame -> interlaced_frame = 1 ;
+ ctx -> frame -> top_field_first = ctx -> frame_type & 1 ;
  }
  else {
- ctx -> picture . interlaced_frame = 0 ;
+ ctx -> frame -> interlaced_frame = 0 ;
  }
  avctx -> color_primaries = buf [ 14 ] ;
  avctx -> color_trc = buf [ 15 ] ;
  avctx -> colorspace = buf [ 16 ] ;
  ctx -> alpha_info = buf [ 17 ] & 0xf ;
```
